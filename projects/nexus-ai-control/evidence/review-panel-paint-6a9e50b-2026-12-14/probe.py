"""Bounded observation of an unmodified production-built UI; not accessibility acceptance."""
import io,json,math,os,time
from pathlib import Path
import pytest
from PIL import Image
import test_purchase_controls as target
from test_governed_purchase import workspace

def bright_pixels(image,rect):
    left=max(0,math.floor(rect['x']));top=max(0,math.floor(rect['y']));right=min(image.width,math.ceil(rect['x']+rect['width']));bottom=min(image.height,math.ceil(rect['y']+rect['height']))
    assert right>left and bottom>top
    return sum(min(p[:3])>160 and sum(p[:3])>570 for p in image.convert('RGB').crop((left,top,right,bottom)).getdata())

@pytest.mark.parametrize('repeat',range(3))
@pytest.mark.parametrize('width',[390,1440])
@pytest.mark.parametrize('theme',['light','dark'])
def test_review_panel_paint(workspace,repeat,width,theme,monkeypatch,record_testsuite_property):
    directory=Path(os.environ['NEXUS_BROWSER_EVIDENCE_DIR']);case=f'{theme}-{width}-{repeat}';observations=[]
    # Fixture controls validate only this simple pixel counter,not semantic visual quality.
    rect=dict(x=0,y=0,width=10,height=10)
    assert bright_pixels(Image.new('RGB',(10,10),(12,41,75)),rect)==0
    assert bright_pixels(Image.new('RGB',(10,10),(238,247,255)),rect)==100
    def capture(page,name):
        if not name.endswith('-review.png'):
            page.screenshot(path=str(directory/(case+'-evidence.png')),animations='disabled');return
        started=time.monotonic()
        for stage in ['immediate','two_frames','delay_750ms']:
            if stage=='two_frames':
                page.evaluate('async () => { await document.fonts.ready; await new Promise(resolve=>requestAnimationFrame(()=>requestAnimationFrame(resolve))); }')
            if stage=='delay_750ms':page.wait_for_timeout(750)
            # Preserve the original first-capture behavior before added DOM instrumentation.
            png=page.screenshot(path=str(directory/(case+'-'+stage+'.png')),animations='disabled')
            metrics=page.locator('.review-controls h3').evaluate("""el=>{
                const r=el.getBoundingClientRect(),s=getComputedStyle(el);
                return {text:el.innerText,rect:{x:r.x,y:r.y,width:r.width,height:r.height},display:s.display,visibility:s.visibility,opacity:s.opacity,color:s.color,font:s.font,font_status:document.fonts.status,dpr:devicePixelRatio,user_agent:navigator.userAgent,viewport:{width:innerWidth,height:innerHeight},panel_background:getComputedStyle(el.parentElement).backgroundColor,control_nodes:[...el.parentElement.querySelectorAll('p,textarea,button')].map(n=>({tag:n.tagName,text:n.tagName==='TEXTAREA'?'':n.innerText,disabled:!!n.disabled,visibility:getComputedStyle(n).visibility,opacity:getComputedStyle(n).opacity}))};
            }""")
            image=Image.open(io.BytesIO(png));rect=metrics['rect'];assert metrics['dpr']==1 and image.width==metrics['viewport']['width'] and metrics['text']=='Approval expired' and metrics['visibility']=='visible' and metrics['opacity']=='1'
            assert rect['x']>=0 and rect['y']>=0 and rect['x']+rect['width']<=image.width and rect['y']+rect['height']<=image.height
            count=bright_pixels(image,rect)
            observations.append(dict(stage=stage,seconds_after_capture_hook_entered=round(time.monotonic()-started,6),heading_bright_pixels=count,heading_paint_observed=count>=20,threshold_pixels=20,post_capture_dom=metrics,file=case+'-'+stage+'.png'))
        assert len({json.dumps(x['post_capture_dom'],sort_keys=True) for x in observations})==1,'Instrumented DOM changed across captures;comparison invalid.'
    monkeypatch.setattr(target,'capture_evidence',capture)
    def record(name,value):record_testsuite_property(case+'.'+name,value)
    target.test_negative_purchase_outcome(workspace,width,'expired',theme,record)
    record_testsuite_property('paint_probe.'+case,json.dumps(dict(case=case,observations=observations,classifier_fixture_controls_passed=2,scope='Simple bright-pixel heading presence with post-capture DOM;not OCR,full panel/text correctness,root cause,representative failure rate,screen reader or production acceptance. Sequential screenshots/evaluation can perturb rendering.'),sort_keys=True))
