"""Offline pixel/hash consistency;no runtime/network or visual/accessibility attestation."""
from pathlib import Path
import argparse,hashlib,json,math,subprocess,xml.etree.ElementTree as E
from PIL import Image,ImageChops
p=argparse.ArgumentParser();p.add_argument('--packet',required=True);p.add_argument('--security',required=True);p.add_argument('--application',required=True);a=p.parse_args();packet=Path(a.packet);sec=Path(a.security);app=Path(a.application);sha=lambda b:hashlib.sha256(b).hexdigest();git=lambda repo,*args:subprocess.check_output(['git','-c','safe.directory='+repo.as_posix(),*args],cwd=repo)
m=json.loads((packet/'manifest.json').read_bytes())
for n,h in m['files_sha256'].items():assert (packet/n).resolve().is_relative_to(packet.resolve()) and sha((packet/n).read_bytes())==h,n
s=json.loads((packet/'observations.json').read_bytes());b=json.loads((packet/'source-binding.json').read_bytes());pairs=json.loads((packet/'prior-panel-comparison.json').read_bytes())
assert s['application_source']==b['application_source']==m['application_source'] and b['source_tree']==git(app,'rev-parse',b['application_source']+'^{tree}').decode().strip()
for n,t in b['source_subtrees'].items():assert git(app,'rev-parse','HEAD:'+n).decode().strip()==t==git(app,'rev-parse',b['application_source']+':'+n).decode().strip()
assert sha((packet/'probe.py').read_bytes())==b['frozen_probe_sha256']
for n in ['backend/browser_tests/test_purchase_controls.py','backend/browser_tests/test_governed_purchase.py']:assert (packet/'source'/Path(n).name).read_bytes()==git(app,'show',b['application_source']+':'+n)
ci=git(sec,'show',b['security_base']+':'+b['existing_ci_path']);assert sha(ci)==b['existing_ci_sha256'] and json.loads(ci)['source']==b['application_source']
assert s['functional_counts']==dict(passed=12,failures=0,errors=0,skipped=0,warnings=60) and '12 passed, 60 warnings' in (packet/'run.log').read_text(encoding='utf-8')
suite=E.parse(packet/'verified.xml').getroot().find('testsuite');assert [int(suite.get(k)) for k in ['tests','failures','errors','skipped']]==[12,0,0,0]
assert len(s['cases'])==len(s['original_case_facts'])==12
count=0
for case in s['cases']:
 assert case['classifier_fixture_controls_passed']==2 and len(case['observations'])==3 and len({json.dumps(o['post_capture_dom'],sort_keys=True) for o in case['observations']})==1
 for o in case['observations']:
  path=packet/'review-captures'/o['file'];assert sha(path.read_bytes())==s['published_review_images_sha256'][o['file']];im=Image.open(path).convert('RGB');r=o['post_capture_dom']['rect'];box=(math.floor(r['x']),math.floor(r['y']),math.ceil(r['x']+r['width']),math.ceil(r['y']+r['height']));pixels=sum(min(p)>160 and sum(p)>570 for p in im.crop(box).get_flattened_data());assert pixels==o['heading_bright_pixels'] and pixels>=o['threshold_pixels']==20 and o['heading_paint_observed'];count+=1
for f in s['original_case_facts']:assert f['action_status']==f['approval_status']=='expired' and f['attempts']==f['mock_dispatch_calls']==0 and f['audit_events']==['policy.require_approval','approval.required','approval.expired'] and not f['browser_errors']
assert count==s['heading_observations']==s['heading_observations_with_paint']==36 and len(s['published_review_images_sha256'])==36
for pair in pairs['pairs']:
 panels=[]
 for v in pair['images']:
  raw=(sec/v['path']).read_bytes();assert sha(raw)==v['png_sha256'] and raw==git(sec,'show',pairs['pinned_security_publication']+':'+v['path']);im=Image.open(sec/v['path']).convert('RGB');assert list(im.size)==v['size'];panels.append(im.crop(tuple(pair['panel_box'])))
 assert panels[0].tobytes()==panels[1].tobytes() and sha(panels[0].tobytes())==pair['panel_rgb_sha256'] and ImageChops.difference(*panels).getbbox() is None
 assert pair['different_rgb_bytes']==0 and pair['panel_rgb_equal']
assert len(pairs['pairs'])==2 and s['former_blank_panel_product_gate'].startswith('WITHDRAWN') and s['both_images']=='HOLD'
cleanup=json.loads((packet/'cleanup.json').read_bytes());assert cleanup['task_owned_fixture_trees_removed']==1
print(json.dumps(dict(audit='PASSED',application_source=b['application_source'],packet_hashes_verified=len(m['files_sha256']),published_review_pngs_verified=36,heading_pixel_observations_recomputed=36,historical_full_panel_pairs_pixel_identical=2,functional_cases_passed=12,failures=0,errors=0,skips=0,probe_warnings=60,private_evidence_images_pixel_verification='NOT_RUN;12privateimages not in public packet',former_blank_panel_product_gate='WITHDRAWN',new_product_ci_image_model_runs=0,both_images='HOLD',scope='Offline consistency;not OCR,full visual/accessibility judgment,preview root cause,wait efficacy,universal rendering reliability or production acceptance.')))
