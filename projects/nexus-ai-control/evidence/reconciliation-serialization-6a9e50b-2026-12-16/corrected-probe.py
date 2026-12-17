"""Observe workspace write admission while one owned synthetic lookup is held."""
from concurrent.futures import ThreadPoolExecutor
from contextlib import closing
import json,threading
import pytest
from fastapi.testclient import TestClient
from sqlalchemy import select,event
from conftest import ctx
from test_flagship_purchase_workflow import login,request_body,decision
from nexus.db import Action,Audit
from nexus.worker import run_once

@pytest.mark.parametrize('first_lookup',['matching','missing'])
def test_reconciliation_serializes_workspace_writes_and_preserves_receipt(ctx,monkeypatch,first_lookup,record_testsuite_property):
 app=ctx['app'];connector=ctx['connector'];held=threading.Event();release=threading.Event();second_lock_attempted=threading.Event();second_lookup_entered=threading.Event();lock=threading.Lock();lookups=[];lock_attempts=[]
 with TestClient(app) as first,TestClient(app) as second,TestClient(app) as reviewer:
  h1=login(first,'owner@nexus.local');h2=login(second,'owner@nexus.local');rh=login(reviewer,'reviewer@nexus.local');payload=request_body(ctx);payload['request']['simulation']='timeout_after_commit'
  submitted=first.post('/v1/console/actions',headers={**h1,'Idempotency-Key':'serialized-reconciliation-0001'},json=payload);assert submitted.status_code==202;aid=submitted.json()['id'];approval=next(x for x in reviewer.get('/v1/approvals').json() if x['action_id']==aid)
  assert decision(first,h1,approval).status_code==403 and decision(reviewer,rh,approval).status_code==200
  assert run_once(ctx['db'],ctx['settings'],connector) and connector.count()==1
  def stored():
   with closing(connector.connect()) as db:return db.execute('SELECT intent,payload FROM results ORDER BY intent').fetchall(),db.execute('SELECT id,intent FROM calls ORDER BY id').fetchall()
  before=stored();lookup=connector.lookup;receipt=lookup(aid)
  with ctx['db']() as db:
   a=db.get(Action,aid);assert a.status=='outcome_unknown' and a.attempts==1;original_events={(x.id,x.event) for x in db.scalars(select(Audit).where(Audit.action_id==aid))}
  def held_lookup(key,envelope=None):
   with lock:index=len(lookups);lookups.append(key)
   if index==0:
    held.set();assert release.wait(15),'Owned first lookup release deadline';return receipt if first_lookup=='matching' else None
   second_lookup_entered.set();return lookup(key,envelope)
  def observe_organization_update(conn,cursor,statement,parameters,context,executemany):
   if statement.lstrip().lower().startswith('update organizations set name=organizations.name'):
    with lock:
     lock_attempts.append('workspace_write_admission')
     if len(lock_attempts)==2:second_lock_attempted.set()
  monkeypatch.setattr(connector,'lookup',held_lookup);event.listen(app.state.engine,'before_cursor_execute',observe_organization_update)
  try:
   with ThreadPoolExecutor(max_workers=2) as pool:
    first_response=pool.submit(first.post,'/v1/actions/'+aid+'/reconcile',headers=h1)
    try:
     assert held.wait(10),'Owned first reconciliation did not reach lookup';second_response=pool.submit(second.post,'/v1/actions/'+aid+'/reconcile',headers=h2)
     assert second_lock_attempted.wait(10),'Owned second write did not reach organization admission'
     second_pending=not second_response.done();second_lookup_blocked=not second_lookup_entered.is_set();assert second_pending and second_lookup_blocked and len(lookups)==1
    finally:release.set()
    a=first_response.result(timeout=10);b=second_response.result(timeout=10)
  finally:
   release.set();event.remove(app.state.engine,'before_cursor_execute',observe_organization_update)
  with ctx['db']() as db:
   saved=db.get(Action,aid);events=list(db.scalars(select(Audit).where(Audit.action_id==aid).order_by(Audit.created,Audit.id)));pairs={(x.id,x.event) for x in events};reconciled=[x for x in events if x.event=='execution.reconciled'];statuses=[x.detail['status'] for x in reconciled]
   assert saved.status=='verified' and saved.attempts==1 and saved.external_ref==receipt['external_ref'] and saved.verification==dict(matched=True,result=receipt,reconciled=True) and original_events.issubset(pairs)
   final_verification=saved.verification
  assert a.status_code==200 and len(lock_attempts)==2
  if first_lookup=='matching':assert a.json()['status']=='verified' and b.status_code==409 and b.json()['error']['code']=='NOT_UNKNOWN' and statuses==['verified'] and len(lookups)==1
  else:assert a.json()['status']=='outcome_unknown' and b.status_code==200 and b.json()['status']=='verified' and statuses==['outcome_unknown','verified'] and len(lookups)==2
  assert stored()==before and connector.count()==1 and not run_once(ctx['db'],ctx['settings'],connector)
  repeat=second.post('/v1/actions/'+aid+'/reconcile',headers=h2);assert repeat.status_code==409 and repeat.json()['error']['code']=='NOT_UNKNOWN'
  assert len(lookups)==(1 if first_lookup=='matching' else 2) and stored()==before
  with ctx['db']() as db:assert {(x.id,x.event) for x in db.scalars(select(Audit).where(Audit.action_id==aid))}==pairs
  record_testsuite_property('reconciliation_serialization.'+first_lookup,json.dumps(dict(first_lookup=first_lookup,first_response_status=a.status_code,first_response_outcome=a.json()['status'],second_response_status=b.status_code,second_response_code=b.json().get('error',{}).get('code'),second_response_outcome=b.json().get('status'),second_write_observed_at_organization_admission=True,second_pending_while_first_lookup_held=second_pending,second_lookup_not_entered_while_first_held=second_lookup_blocked,lookup_calls=len(lookups),reconciled_audit_statuses=statuses,final_status='verified',final_verification=final_verification,stored_business_rows_unchanged=True,stored_mock_calls=connector.count(),execution_attempts=1,original_audit_ids_preserved=True,repeated_verified_reconcile_status=repeat.status_code,repeated_verified_adds_lookup_or_audit=False,scope='Two authenticated local-owner sessions and independent purchase reviewer;disposable SQLite,in-process API and MockBusiness,read-only SQL execution observer plus ThreadPool/Event scheduling. Missing first result is explicit lookup fault injection despite one stored effect. Not PostgreSQL runtime,OS worker,real network/TLS,physical human,load/timeout/SLO or production acceptance.'),sort_keys=True))
