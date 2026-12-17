"""Offline consistency check; no runtime,network,source mutation or acceptance verdict."""
from pathlib import Path
import argparse,hashlib,json,subprocess,xml.etree.ElementTree as E,collections
p=argparse.ArgumentParser();p.add_argument('--application',required=True);p.add_argument('--packet',required=True);args=p.parse_args();app=Path(args.application);packet=Path(args.packet);sha=lambda b:hashlib.sha256(b).hexdigest();git=lambda *a:subprocess.check_output(['git','-c','safe.directory='+app.as_posix(),*a],cwd=app)
m=json.loads((packet/'manifest.json').read_bytes());source=m['application_source']
for n,h in m['files_sha256'].items():assert (packet/n).resolve().is_relative_to(packet.resolve()) and sha((packet/n).read_bytes())==h,n
b=json.loads((packet/'release-manifest.json').read_bytes());ci=json.loads((packet/'ci-completion.json').read_bytes());local=json.loads((packet/'local-validation.json').read_bytes());receipt=json.loads((packet/'capture-receipt.json').read_bytes())
assert source==b['application_source']==ci['source']==local['application_source']==receipt['application_source']
assert b['source_tree']==ci['tree']==local['source_tree']==receipt['source_tree']==git('rev-parse',source+'^{tree}').decode().strip()
for n,h in b['runtime_dependency_inputs_sha256'].items():assert sha(git('show',source+':'+n))==h
for n,t in b['product_subtrees'].items():assert git('rev-parse','HEAD:'+n).decode().strip()==t==git('rev-parse',source+':'+n).decode().strip()
for n in ['frontend/src/main.tsx','backend/browser_tests/test_purchase_controls.py']:
 blob=git('show',source+':'+n);assert (packet/'source'/Path(n).name).read_bytes()==blob
 for label in ['final','capture']:
  run=json.loads((packet/(label+'-run.json')).read_bytes());assert sha(blob.replace(b'\r\n',b'\n'))==sha((app/n).read_bytes().replace(b'\r\n',b'\n')) and sha((app/n).read_bytes())==run['source_files_sha256'][n]
for n,passed,failed in [('baseline',0,1),('fixed',12,0),('final',4,0),('capture',1,0)]:
 root=E.parse(packet/(n+'.xml')).getroot();c={k:sum(int(x.get(k,0)) for x in root.iter('testsuite')) for k in ['tests','failures','errors','skipped']};assert c==dict(tests=passed+failed,failures=failed,errors=0,skipped=0)
assert len(local['final_facts'])==5
for f in local['final_facts']:assert f['action_status']==f['approval_status']=='expired' and f['attempts']==f['mock_dispatch_calls']==0 and not f['browser_errors'] and f['audit_events']==['policy.require_approval','approval.required','approval.expired']
for label in ['final','capture']:
 for values in local['reports'][label]['contrast'].values():assert min(values)>=4.5
assert len(receipt['files_sha256'])==8 and len(receipt['production_assets_sha256'])==14
for n,h in receipt['files_sha256'].items():assert sha((packet/'selected-captures'/n).read_bytes())==h
assert ci['run']['id']==b['ci_run']==49277467252 and ci['run']['conclusion']=='success' and ci['archive_hashes_verified']==len(ci['artifacts'])==7 and len(ci['job_source_guards'])==11
for g in ci['job_source_guards']:
 assert g['tree']==b['source_tree'] and g['checkout']==b['actual_ci_checkout'] and g['conclusion']=='success'
 if g['name'].startswith('frontend ('):assert g['frontend_test_summary']=={'tests':219,'pass':219,'fail':0,'skipped':0}
for n,h in ci['files_sha256'].items():assert sha((packet/n).read_bytes())==h
assert len(ci['reports'])==6 and len(ci['reports']['browser-tests/browser-results.xml']['purchase_control_cases'])==12
for report in ci['reports'].values():assert report['counts']['failures']==report['counts']['errors']==0
assert len(ci['images'])==2
for kind,dirname in [('default','pilot-image-evidence'),('experimental','candidate-image-evidence')]:
 image=ci['images'][kind];assert image==b['images'][kind] and image['source_revision']==b['actual_ci_checkout']
 scan=json.loads((packet/dirname/'vulnerabilities.json').read_bytes());assert image['scan_sha256']==sha((packet/dirname/'vulnerabilities.json').read_bytes()) and image['sbom_sha256']==sha((packet/dirname/'sbom.syft.json').read_bytes())
 assert dict(collections.Counter(x['vulnerability']['severity'] for x in scan['matches']))==image['findings']
 checks=json.loads((packet/dirname/'governed-image-acceptance.json').read_bytes());assert checks['passed'] and len(checks['checks'])==image['governed_image_checks']==21 and all(x['passed'] for x in checks['checks'])
native=json.loads((packet/'candidate-image-evidence/runtime-native-recovery.json').read_bytes());assert native['passed'] and len(native['checks'])==24 and all(x['passed'] for x in native['checks']) and native['recovery']['passed'] and len(native['recovery']['steps'])==39 and not native['recovery']['customer_acceptance'] and not native['recovery']['production_ready']
cleanup=json.loads((packet/'cleanup.json').read_bytes());assert cleanup['count']==len(cleanup['removed_owned_fixture_trees'])==4
print(json.dumps(dict(audit='PASSED',application_source=source,packet_hashes_verified=len(m['files_sha256']),job_source_guards=11,hosted_reports=6,artifact_archive_hashes_recorded=7,final_local_cases=4,overlapping_capture_repeat=1,selected_capture_hashes=8,rebuilt_images=2,both_images='HOLD',rendering_full_accessibility_and_independent_gates='PENDING',scope='Offline consistency only;archive downloads verified during collection,not redownloaded here;no new test,image/model run,independent judgment or production acceptance.')))
