"""Test-only screenshot readiness; no application/network/database overrides."""
import os
from pathlib import Path
import pytest
from playwright.sync_api import expect

@pytest.fixture(autouse=True)
def stable_capture(monkeypatch):
    import test_purchase_controls as target
    def capture(page,name):
        if name.endswith('-review.png'):
            expect(page.locator('.review-controls h3')).to_be_visible()
            expect(page.get_by_role('button',name='Approve action',exact=True)).to_be_visible()
        page.evaluate('async () => { await document.fonts.ready; await new Promise(resolve => requestAnimationFrame(() => requestAnimationFrame(resolve))); }')
        page.screenshot(path=str(Path(os.environ['NEXUS_BROWSER_EVIDENCE_DIR'])/name),animations='disabled')
    monkeypatch.setattr(target,'capture_evidence',capture)
