"""Observe native select events in the unmodified candidate and an isolated HTML control."""
import html,json,os
import pytest
from playwright.sync_api import expect,sync_playwright
from test_governed_purchase import workspace,capture_evidence
from test_keyboard_stop_procurement import sign_in,navigate,tab_to

OBSERVER="""el=>{window.__agentEvents=[];for(const kind of ['keydown','keyup','input','change','focus','blur'])el.addEventListener(kind,event=>{window.__agentEvents.push({kind,key:event.key||null,value:el.value,index:el.selectedIndex,label:el.selectedOptions[0]?.textContent,focused:document.activeElement===el,trusted:event.isTrusted,defaultPrevented:event.defaultPrevented,time:performance.now()})});return [...el.options].map(o=>({value:o.value,label:o.textContent}))}"""
SNAPSHOT="""el=>({value:el.value,index:el.selectedIndex,label:el.selectedOptions[0]?.textContent,focused:document.activeElement===el,time:performance.now()})"""

@pytest.mark.parametrize('theme',['light','dark'])
def test_observe_agent_native_selection(workspace,theme,record_testsuite_property):
    origin,password,ledger,stop_worker,_=workspace;stop_worker()
    with sync_playwright() as p:
        browser=p.chromium.launch(executable_path=os.environ.get('NEXUS_TEST_CHROMIUM') or None)
        page=browser.new_page(viewport={'width':320,'height':1000});page.add_init_script("localStorage.setItem('nexus.appearance','"+theme+"')")
        admissions=[];page.on('request',lambda q:admissions.append(q.url) if q.method=='POST' and q.url==origin+'/v1/agent-runs' else None)
        sign_in(page,origin,'owner@nexus.local',password);navigate(page,'Agent execution');tab_to(page,page.get_by_role('button',name='Start durable run',exact=True));page.keyboard.press('Enter')
        dialog=page.get_by_role('dialog',name='Start a persisted agent run',exact=True);agent=dialog.get_by_role('combobox',name='Active requesting agent',exact=True);expect(agent.get_by_role('option',name='Procurement Atlas',exact=True)).to_have_count(1);tab_to(page,agent)
        options=agent.evaluate(OBSERVER);initial=agent.evaluate(SNAPSHOT)
        def observe(surface,target):
            cycles=[]
            for mode in ['rapid','settled']:
                for cycle in range(4):
                    samples=[]
                    for key in ['Home','ArrowDown','ArrowDown','ArrowDown','ArrowDown']:
                        surface.keyboard.press(key);samples.append({'key':key,'phase':'immediate',**target.evaluate(SNAPSHOT)})
                        if mode=='settled':
                            target.evaluate('el=>new Promise(resolve=>requestAnimationFrame(()=>requestAnimationFrame(()=>resolve(true))))')
                            samples.append({'key':key,'phase':'two_animation_frames',**target.evaluate(SNAPSHOT)})
                    cycles.append({'mode':mode,'cycle':cycle,'samples':samples})
            return {'cycles':cycles,'events':surface.evaluate('window.__agentEvents')}
        app=observe(page,agent);capture_evidence(page,'agent-native-'+theme+'-application.png')
        control=browser.new_page(viewport={'width':320,'height':1000});control.set_content('<label>Isolated native agent<select required>'+''.join('<option value="'+html.escape(o['value'],quote=True)+'"'+(' selected' if o['value']==initial['value'] else '')+'>'+html.escape(o['label'])+'</option>' for o in options)+'</select></label>');native=control.get_by_role('combobox',name='Isolated native agent');control.keyboard.press('Tab');expect(native).to_be_focused();assert native.evaluate(OBSERVER)==options;reference=observe(control,native)
        assert not admissions and ledger.count()==0 and all(s['focused'] for c in app['cycles']+reference['cycles'] for s in c['samples'])
        for c in reference['cycles']:
            if c['mode']=='settled':
                first=c['samples'][1];assert first['value']=='' and first['index']==0
        record_testsuite_property('native_agent_diagnostic.'+theme,json.dumps({'theme':theme,'browser_version':browser.version,'options':options,'initial':initial,'application':app,'isolated_native':reference,'new_run_admissions':0,'business_calls':0,'instrumentation':'Capture-only event listeners and window trace arrays attached after sign-in on the single synthetic agent select; no selection/application-handler/clock/poll overrides. Separate HTML control uses the same options/order/initial value. Two animation-frame observations are not arbitrary user timing or full accessibility acceptance.'},sort_keys=True));browser.close()
