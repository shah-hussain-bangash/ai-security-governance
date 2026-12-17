"""Automated guide rehearsal, not independent manual accessibility acceptance."""
import json
import os
import re
import time
from pathlib import Path

from playwright.sync_api import expect, sync_playwright
from sqlalchemy import select
import test_governed_purchase as original
from nexus.db import Action, Approval, Audit

workspace = original.workspace


def test_single_session_portfolio_walkthrough(workspace, record_testsuite_property):
    origin, password, receiver, _, _ = workspace
    screenshots = Path(os.environ['REHEARSAL_OUTPUT']) / 'captures'
    screenshots.mkdir()
    errors = []
    observations = []
    with sync_playwright() as playwright:
        browser = playwright.chromium.launch(executable_path=os.environ['NEXUS_TEST_CHROMIUM'])
        try:
            context = browser.new_context(viewport={'width': 1440, 'height': 1000})
            page = context.new_page()
            page.on('pageerror', lambda error: errors.append(str(error)))

            def switch(email):
                if page.get_by_role('button', name='Sign out', exact=True).count():
                    page.get_by_role('button', name='Sign out', exact=True).click()
                    expect(page.get_by_role('button', name='Sign in to workspace')).to_be_visible()
                original.sign_in(page, origin, email, password)

            def find_review(action):
                page.get_by_role('link', name=re.compile(r'^Human approvals(?:\s*\d+)?$')).click()
                reference = page.get_by_label('Request reference', exact=True)
                if not reference.is_visible():
                    page.get_by_text('Find by request reference', exact=True).click()
                reference.fill('ACT-' + action['id'][:8].upper())
                page.get_by_role('button', name='Search history', exact=True).click()
                expect(page.get_by_role('button', name='Review request', exact=True)).to_have_count(1)

            for index, simulation in enumerate(['normal', 'timeout_after_commit']):
                started = time.monotonic()
                switch('owner@nexus.local')
                page.get_by_role('button', name='Run governed action', exact=True).click()
                page.locator('select[name="agent"]').select_option(label='Procurement Atlas')
                page.locator('select[name="tool"]').select_option(label='Purchase requests')
                page.locator('input[name="amount"]').fill('12500.00')
                purpose = 'Synthetic portfolio rehearsal ' + simulation
                page.locator('input[name="purpose"]').fill(purpose)
                if simulation != 'normal':
                    page.locator('details.simulation summary').click()
                    page.locator('select[name="simulation"]').select_option(simulation)
                with page.expect_response(lambda r: r.url == origin + '/v1/console/actions' and r.request.method == 'POST') as submitted:
                    page.get_by_role('button', name='Submit for policy evaluation').click()
                assert submitted.value.status == 202
                action = submitted.value.json()
                assert action['status'] == 'awaiting_approval'
                find_review(action)
                page.get_by_role('button', name='Review request', exact=True).click()
                expect(page.get_by_role('button', name='Approve action')).to_be_disabled()
                assert receiver.count() == index
                with workspace.factory() as db:
                    saved = db.get(Action, action['id'])
                    assert saved.attempts == 0 and saved.status == 'awaiting_approval'
                page.get_by_role('button', name='Close dialog').click()
                switch('reviewer@nexus.local')
                find_review(action)
                page.get_by_role('button', name='Review request', exact=True).click()
                expect(page.get_by_text('Immutable SHA-256 fingerprint')).to_be_visible()
                page.locator('textarea[name="comment"]').fill('Independent account reviewed synthetic guide request.')
                if simulation == 'normal':
                    page.screenshot(path=str(screenshots / 'review.png'))
                with page.expect_response(lambda r: r.url.endswith('/decision') and r.request.method == 'POST') as decided:
                    page.get_by_role('button', name='Approve action').click()
                assert decided.value.status == 200
                if page.get_by_role('button', name='Close dialog').count():
                    page.get_by_role('button', name='Close dialog').click()
                switch('owner@nexus.local')
                page.get_by_role('link', name='Execution ledger', exact=True).click()
                row = page.get_by_role('row').filter(has_text='ACT-' + action['id'][:8].upper())
                expected = 'Verified' if simulation == 'normal' else 'Outcome Unknown'
                deadline = time.monotonic() + 25
                while time.monotonic() < deadline:
                    if row.count() and expected in row.inner_text():
                        break
                    page.get_by_role('button', name='Refresh action history', exact=True).click()
                    page.wait_for_timeout(200)
                expect(row).to_contain_text(expected)
                row.click()
                expect(page.get_by_text('Action evidence', exact=True)).to_be_visible()
                before = receiver.count()
                assert before == index + 1
                if simulation != 'normal':
                    page.screenshot(path=str(screenshots / 'unknown.png'))
                    page.get_by_role('button', name='Reconcile', exact=True).click()
                    expect(page.get_by_text('Action evidence', exact=True)).to_have_count(0)
                    row.click()
                    expect(page.get_by_text('Execution Reconciled', exact=True)).to_be_visible()
                expect(page.locator('.timeline-event.evidence-verified')).to_have_count(1)
                page.screenshot(path=str(screenshots / (simulation + '-verified.png')))
                assert receiver.count() == before
                result = receiver.lookup(action['id'])
                assert all(result[k] == v for k, v in {'supplier_id':'SUP-DEMO-104', 'amount':'12500.00', 'currency':'USD', 'purpose':purpose, 'state':'created'}.items())
                with receiver.connect() as business:
                    assert business.execute('SELECT count(*) FROM calls WHERE intent=?', (action['id'],)).fetchone()[0] == 1
                    assert business.execute('SELECT count(*) FROM results WHERE intent=?', (action['id'],)).fetchone()[0] == 1
                with workspace.factory() as db:
                    saved = db.get(Action, action['id'])
                    approval = db.scalar(select(Approval).where(Approval.action_id == saved.id))
                    events = list(db.scalars(select(Audit).where(Audit.action_id == saved.id)))
                    assert saved.status == 'verified' and saved.attempts == 1
                    assert approval.status == 'approved' and approval.approver_id != saved.requester_id
                    assert approval.payload_hash == saved.payload_hash and approval.policy_version == saved.policy_version
                    names = [e.event for e in events]
                    assert ('execution.reconciled' in names) == (simulation != 'normal')
                    observations.append({'scenario':simulation, 'status':saved.status, 'attempts':saved.attempts, 'stored_result_rows':1, 'stored_call_rows':1, 'independent_approver':True, 'approval_binding_matches':True, 'audit_events':names, 'elapsed_seconds':round(time.monotonic()-started,3)})
                page.get_by_role('button', name='Close dialog').click()
            assert receiver.count() == 2 and not errors
            record_testsuite_property('rehearsal.observations', json.dumps(observations))
            record_testsuite_property('rehearsal.browser_version', browser.version)
            record_testsuite_property('rehearsal.scope', 'One browser context; real sign-out/account switches; live original worker never paused/restarted; reference policy and separate MockBusiness SQLite result/call rows; no external HTTPS receiver, model or human acceptance.')
        finally:
            browser.close()
