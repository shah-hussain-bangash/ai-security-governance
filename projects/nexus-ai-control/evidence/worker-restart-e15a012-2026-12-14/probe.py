"""Default supervised workflow across controlled worker replacement.

Controlled termination before approval; replacement after approved queue observation.
No abrupt in-flight crash or uncertain-effect recovery is exercised.
No API fixture admission, direct database writes, forced clock/poll values or
in-process worker calls. Read-only SQL verifies the fixture's stored state.
MockBusiness calls/results are not an independent external purchase table.
"""
import json
import os
import re
import time
from contextlib import closing

import pytest
from playwright.sync_api import expect,sync_playwright
from sqlalchemy import select

from nexus.db import Action,Approval,Audit,DurableRun,DurableStep,User
from test_governed_purchase import workspace,sign_in,capture_evidence


def navigate(page,name):
    menu=page.get_by_role('button',name='Open navigation',exact=True)
    if menu.is_visible():menu.click()
    page.get_by_role('link',name=name,exact=isinstance(name,str)).click()
    if page.viewport_size['width']<700:expect(page.locator('.sidebar')).not_to_be_in_viewport()


def wait_read(factory,predicate):
    deadline=time.monotonic()+35
    while time.monotonic()<deadline:
        with factory() as db:
            result=predicate(db)
            if result:return result
        time.sleep(.15)
    raise AssertionError('Owned worker did not reach the expected persisted checkpoint')


@pytest.mark.parametrize('theme',['light','dark'])
@pytest.mark.parametrize('width',[320,1440])
@pytest.mark.parametrize('outcome',['complete'])
def test_default_supervised_worker_replacement(workspace,width,theme,outcome,record_testsuite_property):
    origin,password,ledger,stop_worker,restart_worker=workspace
    prefix=f'restart-{width}-{theme}'
    purpose='Synthetic supervised UI worker replacement acceptance'
    with sync_playwright() as p:
        browser=p.chromium.launch(executable_path=os.environ.get('NEXUS_TEST_CHROMIUM') or None)
        owner=browser.new_page(viewport={'width':width,'height':1000})
        reviewer=browser.new_page(viewport={'width':width,'height':1000})
        errors=[]
        for page in [owner,reviewer]:
            page.add_init_script("localStorage.setItem('nexus.appearance','"+theme+"')")
            page.on('pageerror',lambda e:errors.append(str(e)))
        sign_in(owner,origin,'owner@nexus.local',password)
        navigate(owner,'Agent execution')
        owner.get_by_role('button',name='Start durable run',exact=True).focus()
        owner.get_by_role('button',name='Start durable run',exact=True).press('Enter')
        form=owner.get_by_role('dialog',name='Start a persisted agent run',exact=True)
        form.get_by_role('combobox',name='Workflow',exact=True).select_option('procurement')
        form.get_by_role('combobox',name='Active requesting agent',exact=True).select_option(label='Procurement Atlas')
        form.get_by_role('combobox',name='Supplier reference',exact=True).select_option(label='SUP-DEMO-104')
        form.get_by_label('Amount USD',exact=True).fill('12500.00')
        form.get_by_role('textbox',name='Purchase purpose',exact=True).fill(purpose)
        expect(form).to_contain_text('Supplier lookup → independent workflow review')
        capture_evidence(owner,prefix+'-create.png')
        with owner.expect_response(lambda r:r.url==origin+'/v1/agent-runs' and r.request.method=='POST') as created:
            form.get_by_role('button',name='Create and queue run',exact=True).click()
        assert created.value.status==201
        run=created.value.json();rid=run['id']
        assert len(run['steps'])==5
        assert [s['kind'] for s in run['steps']]==['checkpoint','governed_action','approval','governed_action','output']
        detail=owner.locator('.live-detail')
        expect(detail.locator('header .live-state')).to_have_text('waiting review',timeout=35000)
        expect(detail.get_by_role('button',name='Approve checkpoint',exact=True)).to_have_count(0)
        with workspace.factory() as db:
            saved=db.get(DurableRun,rid);workflow_hash=saved.payload_hash;author=saved.author_id
            actions=list(db.scalars(select(Action)))
            assert len(actions)==1 and actions[0].envelope['action']=='supplier:read' and actions[0].status=='verified'
        assert ledger.count()==1
        capture_evidence(owner,prefix+'-workflow-wait.png')
        sign_in(reviewer,origin,'reviewer@nexus.local',password)
        navigate(reviewer,'Agent execution')
        rdetail=reviewer.locator('.live-detail')
        expect(rdetail.get_by_role('button',name='Approve checkpoint',exact=True)).to_be_enabled()
        rdetail.get_by_role('button',name='Approve checkpoint',exact=True).click()
        review=reviewer.get_by_role('dialog')
        review.get_by_label('Operator / decision note',exact=True).fill('Independent review of default supervised workflow.')
        capture_evidence(reviewer,prefix+'-workflow-review.png')
        with reviewer.expect_response(lambda r:r.url==origin+'/v1/agent-runs/'+rid+'/decision') as decided:
            review.get_by_role('button',name='Confirm approve',exact=True).click()
        assert decided.value.status==200
        def pending_purchase(db):
            step=db.scalar(select(DurableStep).where(DurableStep.run_id==rid,DurableStep.position==3))
            action=db.get(Action,step.action_id) if step and step.action_id else None
            return action.id if action and action.status=='awaiting_approval' and step.result.get('status')=='awaiting_approval' else None
        aid=wait_read(workspace.factory,pending_purchase)
        with workspace.factory() as db:
            approval=db.scalar(select(Approval).where(Approval.action_id==aid));approval_id=approval.id
            checkpoint=db.scalar(select(DurableStep).where(DurableStep.run_id==rid,DurableStep.position==2))
            reviewer_id=checkpoint.result['reviewer_id'];assert reviewer_id!=author
        assert ledger.count()==1
        stop_worker()
        worker_stopped_at=time.monotonic()
        if outcome=='cancel_pending':
            owner.get_by_role('button',name='Refresh runs',exact=True).click()
            expect(detail.locator('header .live-state')).to_have_text('waiting action')
            detail.get_by_role('button',name='Cancel',exact=True).click()
            modal=owner.get_by_role('dialog');modal.get_by_label('Operator / decision note',exact=True).fill('Cancel the pending synthetic purchase before approval.')
            with owner.expect_response(lambda r:r.url==origin+'/v1/agent-runs/'+rid+'/control') as cancelled:
                modal.get_by_role('button',name='Confirm cancel',exact=True).click()
            assert cancelled.value.status==200 and cancelled.value.json()['status']=='cancelled'
            expected='cancelled'
        else:
            navigate(reviewer,re.compile(r'^Human approvals'))
            reviewer.get_by_role('button',name='Review request',exact=True).click()
            expect(reviewer.get_by_text('Immutable SHA-256 fingerprint',exact=True)).to_be_visible()
            reviewer.locator('textarea[name="comment"]').fill('Independent review of the exact synthetic USD purchase.')
            capture_evidence(reviewer,prefix+'-business-review.png')
            with reviewer.expect_response(lambda r:r.url.endswith('/decision') and '/approvals/' in r.url) as approved:
                reviewer.get_by_role('button',name='Approve action',exact=True).click()
            assert approved.value.status==200
            with workspace.factory() as db:
                queued=db.get(Action,aid); queued_approval=db.get(Approval,approval_id)
                assert queued.status=='queued' and queued.attempts==0
                assert queued_approval.status=='approved' and queued_approval.approver_id==reviewer_id
                assert not list(db.scalars(select(Audit).where(Audit.action_id==aid,Audit.event=='execution.started')))
                queued_payload_hash=queued.payload_hash
            assert ledger.count()==1
            navigate(reviewer,'Execution ledger')
            reference='ACT-'+aid[:8].upper()
            queued_row=reviewer.get_by_role('row').filter(has_text=reference)
            expect(queued_row).to_contain_text('Queued')
            capture_evidence(reviewer,prefix+'-approved-queued.png')
            # Bounded observation, not an asserted outage duration or SLO.
            reviewer.wait_for_timeout(1200)
            with workspace.factory() as db:
                still_queued=db.get(Action,aid)
                assert still_queued.status=='queued' and still_queued.attempts==0
                assert still_queued.payload_hash==queued_payload_hash
            assert ledger.count()==1
            stopped_observation_seconds=time.monotonic()-worker_stopped_at
            replacement_started_at=time.monotonic()
            restart_worker()
            expected='succeeded'
        expect(detail.locator('header .live-state')).to_have_text(expected,timeout=35000)
        with workspace.factory() as db:
            saved=db.get(DurableRun,rid);purchase=db.get(Action,aid);approval=db.get(Approval,approval_id)
            steps=list(db.scalars(select(DurableStep).where(DurableStep.run_id==rid).order_by(DurableStep.position)))
            events=list(db.scalars(select(Audit).order_by(Audit.created)))
            assert saved.payload_hash==workflow_hash and saved.status==expected
            assert purchase.payload_hash==queued_payload_hash
            assert purchase.envelope['arguments']==dict(supplier_id='SUP-DEMO-104',amount='12500.00',currency='USD',purpose=purpose)
            pevents=[e.event for e in events if e.action_id==aid]
            workflow_reviews=[e for e in events if e.event=='agent_run.review_approve' and e.detail.get('run_id')==rid]
            assert len(workflow_reviews)==1 and workflow_reviews[0].actor==reviewer_id
            if outcome=='complete':
                assert saved.cursor==5 and all(s.status=='completed' for s in steps)
                assert purchase.status=='verified' and purchase.attempts==1 and approval.status=='approved' and approval.approver_id==reviewer_id
                assert pevents.count('execution.started')==pevents.count('execution.verified')==pevents.count('approval.approved')==1
            else:
                assert purchase.status=='cancelled' and approval.status=='cancelled' and purchase.attempts==0
                assert 'execution.started' not in pevents and 'execution.verified' not in pevents
                assert steps[4].status=='cancelled'
        with closing(ledger.connect()) as business:
            rows=business.execute('SELECT intent,payload FROM results').fetchall();calls=business.execute('SELECT intent FROM calls').fetchall()
        purchases=[(i,json.loads(v)) for i,v in rows if json.loads(v)['state']=='created']
        suppliers=[(i,json.loads(v)) for i,v in rows if json.loads(v)['state']=='found']
        assert len(suppliers)==1 and len(purchases)==(1 if outcome=='complete' else 0)
        assert len(rows)==len(calls)==ledger.count()==(2 if outcome=='complete' else 1)
        if purchases:assert purchases[0][0]==aid and purchases[0][1]['amount']=='12500.00'
        assert not errors and owner.evaluate('document.documentElement.scrollWidth <= innerWidth')
        detail.locator('header').scroll_into_view_if_needed()
        capture_evidence(owner,prefix+'-final.png')
        record_testsuite_property('default_restart.'+prefix,json.dumps({'browser_version':browser.version,'viewport_height':1000,'outcome':'controlled_worker_replacement','stopped_observation_seconds':round(stopped_observation_seconds,3),'replacement_to_observed_final_seconds':round(time.monotonic()-replacement_started_at,3),'queued_before_replacement':True,'queued_purchase_attempts':0,'width':width,'theme':theme,'run_status':expected,'checkpoints':5,'workflow_review_events':len(workflow_reviews),'independent_reviewer':reviewer_id!=author,'business_status':purchase.status,'purchase_attempts':purchase.attempts,'supplier_results':len(suppliers),'purchase_results':len(purchases),'total_mock_calls':len(calls),'purchase_audit_events':pevents,'page_errors':errors},sort_keys=True))
        browser.close()
