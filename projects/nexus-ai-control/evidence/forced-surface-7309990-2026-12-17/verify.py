"""Offline source/report/image/capture consistency only. No API,SQL,model,network,build or scan."""
from pathlib import Path
from collections import Counter
import argparse,hashlib,json,struct,subprocess,xml.etree.ElementTree as E
p=argparse.ArgumentParser();p.add_argument('--application-checkout',type=Path);args=p.parse_args();r=Path(__file__).resolve().parent;sha=lambda x:hashlib.sha256(x).hexdigest();m=json.loads((r/'manifest.json').read_bytes());source='7309990cb39bea01586ea3fa5651871504814d56';assert m['application_source']==source
for n,h in m['files_sha256'].items():assert sha((r/n).read_bytes())==h,n
ci=json.loads((r/'ci-completion.json').read_bytes());binding=json.loads((r/'source/binding.json').read_bytes());assert ci['source']==binding['application_source']==source and ci['tree']==binding['source_tree']=='fadf8fcc7ac5d3411619328f1faee2bf5fbbb0b9'
assert ci['run']['id']==49985034481 and ci['run']['conclusion']=='success' and len(ci['job_source_guards'])==11 and len(ci['artifacts'])==ci['archive_hashes_verified']==7
assert all(x['tree']==ci['tree'] and x['checkout']==ci['actual_checkout'] and x['conclusion']=='success' for x in ci['job_source_guards'])
for n,h in ci['files_sha256'].items():assert sha((r/n).read_bytes())==h
for n,report in ci['reports'].items():
 xml=E.parse(r/n);counts={k:sum(int(x.get(k,0)) for x in xml.iter('testsuite')) for k in ['tests','failures','errors','skipped']};assert all(report['counts'][k]==v for k,v in counts.items()) and counts['failures']==counts['errors']==0
 if n=='browser-tests/browser-results.xml':assert counts['tests']==92 and counts['skipped']==0 and len(report['forced_surface_cases'])==4 and set(report['forced_surface_cases'].values())=={'passed'}
 if n.startswith(('backend-tests-','postgresql-tests/postgresql-ci')):assert len(report['envelope_cases'])==len(report['cutoff_cases'])==3 and set(report['envelope_cases'].values())==set(report['cutoff_cases'].values())=={'passed'}
for kind,folder,name in [('default','pilot-image-evidence','build-evidence.json'),('experimental','candidate-image-evidence','candidate-build-evidence.json')]:
 b=json.loads((r/folder/name).read_bytes());scan=json.loads((r/folder/'vulnerabilities.json').read_bytes());accept=json.loads((r/folder/'governed-image-acceptance.json').read_bytes());assert b['source_revision']==ci['actual_checkout'] and b['scan_sha256']==sha((r/folder/'vulnerabilities.json').read_bytes()) and b['sbom_sha256']==sha((r/folder/'sbom.syft.json').read_bytes());assert not scan.get('ignoredMatches',[]) and dict(Counter(x['vulnerability']['severity'] for x in scan['matches']))==b['matches_by_severity']==ci['images'][kind]['findings'];assert accept['passed'] and len(accept['checks'])==21 and all(x['passed'] for x in accept['checks']) and accept['image_id']==b['local_image_id'];assert ci['images'][kind]['adoption']=='HOLD' and ci['images'][kind]['finding_disposition']=='OPEN'
for folder,tests,failures in [('initial',4,0),('baseline',4,2),('fixed',4,0),('components',9,0),('keyboard',14,0)]:
 xml=E.parse(r/'local'/folder/'results.xml');counts={k:sum(int(x.get(k,0)) for x in xml.iter('testsuite')) for k in ['tests','failures','errors','skipped']};assert counts==dict(tests=tests,failures=failures,errors=0,skipped=0)
 if folder in ['baseline','fixed']:
  cases=[json.loads(x.get('value')) for x in xml.iter('property') if x.get('name','').startswith('forced_motion.')];assert len(cases)==4
  for c in cases:
   assert c['surface']['background_alpha']==(0 if folder=='baseline' and c['theme']=='dark' else 1) and c['media']['forced_colors'] and c['media']['reduced_motion'] and c['motion']['failures']==[] and c['escape_restores_focus'] and c['run_or_action_admissions']==c['receiver_effects']==0 and not c['page_errors']
   for v in c['focus'].values():assert v['focused'] and v['focus_visible'] and v['outline_style']=='solid' and v['outline_width']>=2
captures=json.loads((r/'captures/receipt.json').read_bytes());assert captures['application_source']==source and len(captures['selected'])==20 and len(captures['production_assets_sha256'])==14
for c in captures['selected']:
 raw=(r/'captures'/c['name']).read_bytes();assert sha(raw)==c['sha256'] and raw[:8]==b'\x89PNG\r\n\x1a\n' and list(struct.unpack('>II',raw[16:24]))==[c['width'],c['height']] and c['visually_inspected']
cleanup=json.loads((r/'cleanup.json').read_text(encoding='utf-8-sig'));assert len(cleanup['roots'])==8 and all(x['removed'] and x['reparse_points']==0 for x in cleanup['roots'])
failed=E.parse(r/'history/ci-browser-c8f6421/browser-results.xml');counts={k:sum(int(x.get(k,0)) for x in failed.iter('testsuite')) for k in ['tests','failures','errors','skipped']};assert counts==dict(tests=92,failures=4,errors=0,skipped=0)
failures=[x for x in failed.iter('testcase') if x.find('failure') is not None];assert len(failures)==4 and all(x.get('classname')=='browser_tests.test_runtime_forced_colors' and x.find('failure').get('message')=="KeyError: 'NEXUS_TEST_CHROMIUM'" for x in failures)
old=json.loads((r/'history/images-c8f6421/retained-superseded-evidence.json').read_bytes());assert old['source']=='c8f6421c4f2b6ab4fc6e60819e03c1459620c9cf' and old['run']['conclusion']=='cancelled' and len(old['job_source_guards'])==2
for n,h in old['files_sha256'].items():assert sha((r/'history/images-c8f6421'/n).read_bytes())==h
for x in old['images'].values():assert x['adoption']=='HOLD' and x['finding_disposition']=='OPEN'
for folder in ['initial','surface','superseded-validation']:
 inner=json.loads((r/'protocols'/folder/'freeze-manifest.json').read_bytes())
 for n,h in inner['files_sha256'].items():assert sha((r/'protocols'/folder/n).read_bytes())==h
source_checked=False
if args.application_checkout:
 a=args.application_checkout.resolve()
 def git(*x):return subprocess.check_output(['git','-c','safe.directory='+a.as_posix(),*x],cwd=a)
 for n,h in binding['runtime_subtrees'].items():assert git('rev-parse','HEAD:'+n).decode().strip()==h
 for n,h in binding['files_sha256_lf'].items():assert sha(git('show','HEAD:'+n).replace(b'\r\n',b'\n'))==h
 for n,h in binding['unchanged_component_trees'].items():assert git('rev-parse',binding['baseline_source']+':'+n).decode().strip()==git('rev-parse',source+':'+n).decode().strip()==h
 frozen=(r/'protocols/surface/test_runtime_forced_colors.py').read_bytes().replace(b'\r\n',b'\n');permanent=git('show','HEAD:backend/browser_tests/test_runtime_forced_colors.py').replace(b'\r\n',b'\n');assert frozen.count(b'surface=dialog.evaluate("""')==1 and permanent==frozen.replace(b'surface=dialog.evaluate("""',b'surface=dialog.evaluate(r"""').replace(b"os.environ['NEXUS_TEST_CHROMIUM']",b"os.environ.get('NEXUS_TEST_CHROMIUM') or None")
 for folder in ['initial','surface','validation','superseded-validation']:
  receipt=json.loads((r/'protocols'/folder/'freeze-receipt.json').read_bytes())
  for n in receipt['files']:assert git('show',receipt['freeze_commit']+':'+n)==(r/'protocols'/folder/Path(n).relative_to(receipt['folder'])).read_bytes()
 source_checked=True
print(json.dumps(dict(application_source=source,payload_hashes=len(m['files_sha256']),source_binding_checked=source_checked,ci_jobs=11,artifact_zip_hashes=7,hosted_browser_passes=92,explicit_baseline_failures=2,local_fixed_passes=4,local_component_passes=9,local_keyboard_passes=14,final_inspected_captures=20,images='HOLD/HOLD',independent_bilingual_review='PENDING BY USER DECISION',production_acceptance=False)))
