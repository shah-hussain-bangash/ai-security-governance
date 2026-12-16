"""Two authenticated sessions reconcile one synthetic purchase; deterministic stale lookup."""
from concurrent.futures import ThreadPoolExecutor
from contextlib import closing
import json,threading
import pytest
from fastapi.testclient import TestClient
from sqlalchemy import select
from conftest import ctx
from test_flagship_purchase_workflow import login,request_body,decision
from nexus.db import Action,Audit
from nexus.worker import run_once

@pytest.mark.parametrize('delayed_receipt',['matching','missing'])
def test_late_reconciliation_cannot_overwrite_verified_evidence(ctx,monkeypatch,delayed_receipt,record_testsuite_property):
 app=ctx['app'];connector=ctx['connector'];entered=threading.Event();release=threading.Event();lock=threading.Lock();lookups=[]
 with TestClient(app) as first,TestClient(app) as second,TestClient(app) as reviewer:
  h1=login(first,'owner@nexus.local');h2=login(second,'owner@nexus.local');rh=login(reviewer,'reviewer@nexus.local')
  payload=request_body(ctx);payload['request']['simulation']='timeout_after_commit';submitted=first.post('/v1/console/actions',headers={**h1,'Idempotency-Key':'concurrent-reconciliation-0001'},json=payload);assert submitted.status_code==202;aid=submitted.json()['id'];approval=next(x for x in reviewer.get('/v1/approvals').json() if x['action_id']==aid);assert decision(first,h1,approval).status_code==403 and decision(reviewer,rh,approval).status_code==200
  assert run_once(ctx['db'],ctx['settings'],connector) and connector.count()==1
  with ctx['db']() as db:
   a=db.get(Action,aid);assert a.status=='outcome_unknown' and a.attempts==1;original_events={(x.id,x.event) for x in db.scalars(select(Audit).where(Audit.action_id==aid))}
  def stored():
   with closing(connector.connect()) as db:return db.execute('SELECT intent,payload FROM results ORDER BY intent').fetchall(),db.execute('SELECT id,intent FROM calls ORDER BY id').fetchall()
  before=stored();lookup=connector.lookup;receipt=lookup(aid)
  def held_lookup(key,envelope=None):
   with lock:index=len(lookups);lookups.append(key)
   if index==0:
    entered.set();assert release.wait(15),'Owned delayed reconciliation release deadline'
    return receipt if delayed_receipt=='matching' else None
   return lookup(key,envelope)
  monkeypatch.setattr(connector,'lookup',held_lookup)
  with ThreadPoolExecutor(max_workers=2) as pool:
   slow=pool.submit(first.post,'/v1/actions/'+aid+'/reconcile',headers=h1)
   try:
    assert entered.wait(10),'Owned first reconciliation did not reach lookup'
    fast=pool.submit(second.post,'/v1/actions/'+aid+'/reconcile',headers=h2).result(timeout=10);assert fast.status_code==200 and fast.json()['status']=='verified';winner=fast.json()
   finally:release.set()
   late=slow.result(timeout=10)
  with ctx['db']() as db:
   final=db.get(Action,aid);events=[(x.id,x.event) for x in db.scalars(select(Audit).where(Audit.action_id==aid))];status=final.status;verification=final.verification;external_ref=final.external_ref;attempts=final.attempts
  facts=dict(delayed_receipt=delayed_receipt,first_response_status=late.status_code,first_response_code=late.json().get('error',{}).get('code'),winner_response_status=fast.status_code,final_status=status,final_verification=verification,winning_verification=winner['verification'],final_external_ref=external_ref,winning_external_ref=winner['external_ref'],reconciliation_events=sum(n=='execution.reconciled' for _,n in events),original_audit_ids_preserved=original_events.issubset(set(events)),execution_attempts=attempts,stored_business_rows_unchanged=stored()==before,stored_mock_calls=connector.count(),lookup_calls=len(lookups),scope='Two authenticated sessions of one local owner,independent purchase reviewer,in-process API and controlled ThreadPool/Event scheduling,MockBusiness persisted rows. No OS/network/real TLS/customer/production acceptance.')
  record_testsuite_property('reconciliation_race.'+delayed_receipt,json.dumps(facts,sort_keys=True))
  assert late.status_code==409 and late.json()['error']['code']=='RECONCILIATION_CHANGED',facts
  assert status=='verified' and verification==winner['verification'] and external_ref==winner['external_ref'] and attempts==1
  assert sum(n=='execution.reconciled' for _,n in events)==1 and original_events.issubset(set(events)) and stored()==before and connector.count()==1 and len(lookups)==2
