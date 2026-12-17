"""Offline Git/hash/PNG observation checks; requires Pillow, no app/browser/network calls."""
from pathlib import Path
import argparse,hashlib,json,re,subprocess,xml.etree.ElementTree as E
from PIL import Image
def luminance(rgb):
 v=[x/255 for x in rgb];return sum((x/12.92 if x<=.04045 else ((x+.055)/1.055)**2.4)*w for x,w in zip(v,[.2126,.7152,.0722]))
def ratio(a,b):
 lo,hi=sorted([luminance(a),luminance(b)]);return (hi+.05)/(lo+.05)
def main():
 p=argparse.ArgumentParser();p.add_argument('--security',type=Path,required=True);p.add_argument('--application',type=Path,required=True);a=p.parse_args();sec=a.security.resolve();app=a.application.resolve();folder='projects/nexus-ai-control/evidence/dark-focus-pixels-b1446b7-2026-12-16';root=sec/folder;sha=lambda b:hashlib.sha256(b).hexdigest();read=lambda n:json.loads((root/n).read_bytes());git=lambda repo,*args:subprocess.check_output(['git','-c','safe.directory='+repo.as_posix(),'-c','core.longpaths=true',*args],cwd=repo)
 m=read('manifest.json');source=m['application_source'];assert source=='b1446b761433e6b5e4e0bcd75f51127e37aa7c4b';assert {p.relative_to(root).as_posix() for p in root.rglob('*') if p.is_file() and p.name!='manifest.json'}==set(m['files_sha256'])
 for n,h in m['files_sha256'].items():
  path=root/n;assert path.resolve().is_relative_to(root) and not path.is_symlink() and sha(path.read_bytes())==h==sha(git(sec,'show','HEAD:'+folder+'/'+n))
 binding=read('source-binding.json')
 for n,h in binding['runtime_subtrees'].items():assert git(app,'rev-parse','HEAD:'+n).decode().strip()==h==git(app,'rev-parse',source+':'+n).decode().strip()
 for n,h in binding['root_input_sha256_lf'].items():assert sha(git(app,'show','HEAD:'+n).replace(b'\r\n',b'\n'))==h
 for label in ['initial','revised']:
  spec=binding['protocols'][label];f=read(label+'/frozen-protocol/freeze-manifest.json')
  for n,h in f['files_sha256'].items():assert sha((root/label/'frozen-protocol'/n).read_bytes())==h==sha(git(app,'show',spec['commit']+':'+spec['folder']+'/'+n))
  xml=E.parse(root/label/'results.xml');c={k:sum(int(x.get(k,0)) for x in xml.iter('testsuite')) for k in ['tests','failures','errors','skipped']};assert c==dict(tests=2,failures=2 if label=='initial' else 0,errors=0,skipped=0)
 data=read('observations.json');assert data['application_source']==source and len(data['cases'])==2 and not data['wcag_conformance_accepted']
 values=[];points=0
 for case in data['cases']:
  assert case['browser']=='159.0.8154.59' and case['width'] in [320,1440] and case['no_run_admissions'] and case['business_calls']==0 and case['escape_returns_focus'] and case['reference_style_removed'] and len(case['observations'])==2
  for o in case['observations']:
   stem='dark-focus-'+str(case['width'])+'-'+o['control'];focused=root/'revised/captures'/(stem+'-focused.png');reference=root/'revised/captures'/(stem+'-reference-cue-hidden.png');assert sha(focused.read_bytes())==o['focused_png_sha256'] and sha(reference.read_bytes())==o['reference_png_sha256'];actual=Image.open(focused).convert('RGBA');ref=Image.open(reference).convert('RGBA');assert actual.size==ref.size==(case['width'],1000);computed=o['computed'];assert computed['focused'] and computed['focusVisible'] and computed['dpr']==1
   css=[int(float(x)) for x in re.findall(r'[\d.]+',computed['color'])[:3]];assert len(o['samples'])==4
   for sample in o['samples']:
    fg=actual.getpixel(tuple(sample['cue_xy']));bg=actual.getpixel(tuple(sample['adjacent_xy']));under=ref.getpixel(tuple(sample['cue_xy']));assert list(fg)==sample['cue_pixel_rgba'] and list(bg)==sample['original_adjacent_rgba'] and list(under)==sample['reference_under_cue_rgba'] and css==sample['cue_css_rgb'] and fg[:3]!=under[:3]
    for field,x,y in [('rendered_adjacent_ratio',fg[:3],bg[:3]),('css_adjacent_ratio',css,bg[:3]),('css_reference_ratio',css,under[:3])]:
     measured=ratio(x,y);assert abs(measured-sample[field])<1e-12 and measured>=3;values.append(measured)
    points+=1
 assert points==16 and len(values)==48
 for n,h in read('capture-receipt.json')['files_sha256'].items():assert sha((root/n).read_bytes())==h
 assert read('initial/protocol.json')['production_assets_sha256']==read('revised/protocol.json')['production_assets_sha256']==binding['production_assets_sha256']
 print(json.dumps(dict(application_source=source,protocol_freeze_commit=binding['protocols']['revised']['commit'],payload_file_hashes=len(m['files_sha256']),initial_measurement_guard_failures=2,revised_browser_passes=2,revised_failures=0,revised_errors=0,revised_skips=0,selected_points=16,recomputed_comparisons=48,minimum_comparison=min(values),wcag_conformance_accepted=False,scope='Unsigned offline retained-PNG/hash/CSS-metadata consistency,not new browser/model/scan,human/AT or production acceptance.')))
if __name__=='__main__':main()
