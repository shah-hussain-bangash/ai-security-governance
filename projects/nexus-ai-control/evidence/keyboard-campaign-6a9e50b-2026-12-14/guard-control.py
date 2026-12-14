"""Negative controls for helper-fixture activation;no real browser objects or application state."""
import json
import pytest
from playwright.sync_api import Locator,Page,Mouse,Touchscreen

@pytest.mark.parametrize('cls,method,args',[(Locator,'focus',()),(Page,'click',('#guard-placeholder',)),(Mouse,'move',(0,0)),(Touchscreen,'tap',(0,0))])
def test_non_keyboard_helper_is_rejected(cls,method,args,record_testsuite_property):
    # With guards absent these null-instance calls fail differently;they cannot act on any live browser.
    with pytest.raises(AssertionError,match='Disallowed mouse/direct-focus/form helper'):
        getattr(cls,method)(None,*args)
    record_testsuite_property('keyboard_guard.'+cls.__name__,json.dumps(dict(method=method,blocked_before_browser_action=True,null_instance_only=True)))
