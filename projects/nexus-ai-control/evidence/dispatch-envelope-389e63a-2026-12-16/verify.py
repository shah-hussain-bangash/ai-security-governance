"""Offline current-candidate integrity/crypto verifier;existing cryptography dependency required."""
from pathlib import Path
import argparse,ast,hashlib,json,struct,subprocess,sys,xml.etree.ElementTree as E
sys.dont_write_bytecode=True

def main():
 p=argparse.ArgumentParser();p.add_argument('--security',type=Path,required=True);p.add_argument('--application',type=Path,required=True);a=p.parse_args();sec=a.security.resolve();app=a.application.resolve();folder='projects/nexus-ai-control/evidence/dispatch-envelope-389e63a-2026-12-16';root=sec/folder;sha=lambda b:hashlib.sha256(b).hexdigest();read=lambda n:json.loads((root/n).read_bytes());git=lambda repo,*args:subprocess.check_output(['git','-c','safe.directory='+repo.as_posix(),'-c','core.longpaths=true',*args],cwd=repo)
 manifest=read('manifest.json');source=manifest['application_source'];assert source=='389e63ae15800f92ec19ced5c36a725ebc5514cb'
 assert {p.relative_to(root).as_posix() for p in root.rglob('*') if p.is_file() and p.name!='manifest.json'}==set(manifest['files_sha256'])
 assert (root/'manifest.json').read_bytes()==git(sec,'show','HEAD:'+folder+'/manifest.json')
 for n,h in manifest['files_sha256'].items():
  path=root/n;assert not Path(n).is_absolute() and '..' not in Path(n).parts and path.resolve().is_relative_to(root) and not path.is_symlink();assert sha(path.read_bytes())==h==sha(git(sec,'show','HEAD:'+folder+'/'+n))
 binding=read('source/binding.json');assert binding['application_source']==source and binding['schema']==12 and binding['console']=='0.16.2' and git(app,'rev-parse',source+'^{tree}').decode().strip()==binding['assessed_tree']
 for n,h in binding['runtime_subtrees'].items():assert git(app,'rev-parse','HEAD:'+n).decode().strip()==h==git(app,'rev-parse',source+':'+n).decode().strip()
 for n,h in binding['files_sha256_lf'].items():assert sha(git(app,'show','HEAD:'+n).replace(b'\r\n',b'\n'))==h
 assert set(git(app,'diff','--name-only',binding['baseline_source'],source,'--','backend','frontend','scripts','.github/workflows','infra','contracts','policies','sdk').decode().splitlines())=={'backend/nexus/worker.py','backend/tests/test_dispatch_envelope_integrity.py'}
 for ancestor in binding['preserved_stack_ancestors']:assert subprocess.run(['git','-c','safe.directory='+app.as_posix(),'merge-base','--is-ancestor',ancestor,source],cwd=app,capture_output=True).returncode==0
 port=binding['pr119_regression'];assert sha(git(app,'show',source+':'+port['path']).replace(b'\r\n',b'\n'))==port['canonical_sha256']
 for local,kind in [('frozen-integrity-protocol','integrity'),('frozen-final-protocol','final')]:
  frozen=read(local+'/freeze-manifest.json');spec=binding['protocol_freezes'][kind]
  for n,h in frozen['files_sha256'].items():assert sha((root/local/n).read_bytes())==h==sha(git(app,'show',spec['commit']+':'+spec['folder']+'/'+n))
 assert (root/'frozen-integrity-protocol/test_dispatch_envelope_integrity.py').read_bytes().replace(b'\r\n',b'\n')==git(app,'show',source+':backend/tests/test_dispatch_envelope_integrity.py').replace(b'\r\n',b'\n')
 worker=git(app,'show',source+':backend/nexus/worker.py').decode();assert worker.index('not isinstance(candidate.envelope, dict)')<worker.index("Grant.scope == candidate.envelope['action']")
 sys.path.insert(0,str(root));from operator_source_review import review
 assert review(app,source)==read('source/operator-facts.json')
 def counts(name):
  x=E.parse(root/name);return {k:sum(int(s.get(k,0)) for s in x.iter('testsuite')) for k in ['tests','failures','errors','skipped']}
 assert counts('integrity/baseline/results.xml')==dict(tests=3,failures=3,errors=0,skipped=0) and counts('integrity/fixed/results.xml')==dict(tests=3,failures=0,errors=0,skipped=0)
 for phase,statuses,effects in [('baseline',['queued','queued'],0),('fixed',['blocked','verified'],1)]:
  rows=read('integrity/'+phase+'/selected-synthetic-rows.json')['cases'];assert len(rows)==3
  for case in rows:
   assert [x['status'] for x in case['actions']]==statuses and len(case['receiver_results'])==len(case['receiver_calls'])==effects
   if phase=='fixed':assert case['actions'][0]['reason']=='DISPATCH_AUTHORIZATION_CHANGED' and all(x['status']=='approved' for x in case['approvals'])
 for group,n in [('components',18),('native',3),('inflight',1),('keyboard',14),('stale',4),('unmatched',4)]:assert counts('local/'+group+'/results.xml')==dict(tests=n,failures=0,errors=0,skipped=0)
 ci=read('ci-completion.json');assert ci['source']==source and ci['tree']==binding['assessed_tree'] and ci['run']['id']==49787108199 and ci['run']['conclusion']=='success' and len(ci['job_source_guards'])==11 and ci['archive_hashes_verified']==7
 assert {x['checkout'] for x in ci['job_source_guards']}=={ci['actual_checkout']} and {x['tree'] for x in ci['job_source_guards']}=={binding['assessed_tree']}
 for name,expected in [('backend-tests-3.12/test-results.xml',(2771,22)),('backend-tests-3.14/test-results.xml',(2771,22)),('postgresql-tests/postgresql-ci-results.xml',(2752,17))]:
  c=counts(name);assert c['failures']==c['errors']==0 and c['tests']-c['skipped']==expected[0] and c['skipped']==expected[1]
  cases=[x for x in E.parse(root/name).iter('testcase') if 'test_dispatch_envelope_integrity' in x.get('classname','')];assert len(cases)==3 and all(x.find('failure') is None and x.find('error') is None and x.find('skipped') is None for x in cases)
  cutoff=[x for x in E.parse(root/name).iter('testcase') if 'test_dispatch_cutoff_atomicity' in x.get('classname','')];assert len(cutoff)==3 and all(x.find('failure') is None and x.find('error') is None and x.find('skipped') is None for x in cutoff)
 assert counts('postgresql-tests/postgresql-recovery-ci-results.xml')==dict(tests=24,failures=0,errors=0,skipped=0)
 assert counts('browser-tests/browser-results.xml')==dict(tests=88,failures=0,errors=0,skipped=0) and counts('windows-local-tests/windows-local-results.xml')==dict(tests=23,failures=0,errors=0,skipped=1)
 frontend=read('frontend-summary.json');assert frontend['application_source']==source and len(frontend['records'])==2 and all(x['counts']['pass']==219 and x['counts']['fail']==x['counts']['skipped']==0 for x in frontend['records'])
 images=read('image-comparison.json');assert images['current_source']==source and not images['risk_acceptance'] and not images['suppression_or_waiver']
 for label,folder_name,build_name in [('default','pilot-image-evidence','build-evidence.json'),('experimental','candidate-image-evidence','candidate-build-evidence.json')]:
  b=read(folder_name+'/'+build_name);assert b['source_revision']==ci['actual_checkout'] and b['scan_sha256']==sha((root/folder_name/'vulnerabilities.json').read_bytes()) and b['sbom_sha256']==sha((root/folder_name/'sbom.syft.json').read_bytes())
  acceptance=read(folder_name+'/governed-image-acceptance.json');assert acceptance['passed'] and len(acceptance['checks'])==21 and all(x['passed'] for x in acceptance['checks']) and acceptance['image_id']==b['local_image_id']
  row=next(x for x in images['images'] if x['kind']==label);assert row['adoption']=='HOLD' and row['finding_disposition']=='OPEN' and row['current_receipt_digest']==b['local_image_id'] and row['current_matches_by_severity']==b['matches_by_severity']
 sys.path.insert(0,str(app/'backend'));from nexus.audit_signature import verify
 signed=root/'local/components/public';proof=json.loads((signed/'selected-synthetic-records.json').read_bytes());assert proof['application_source']==source;verified=verify((signed/'signed-metadata.json').read_bytes(),(signed/'fixture-public-key.pem').read_bytes(),'northstar','staging');assert verified['authenticated_signature']
 assert [x['exit_code'] for x in proof['cli_outcomes']]==[0,1,1,1]
 model=read('model/measurement-summary.json');assert model['application_source']==source and model['actual_model_calls']==6 and model['fixture_dispatches']==6 and model['actual_pipeline_controls']==36 and model['fixture_pipeline_controls']==35 and not model['quality_accepted'] and model['qualified_reviewer'] is None and model['independently_reviewed_reference_labels'] is None
 assert counts('model/fault-results.xml')==dict(tests=18,failures=0,errors=0,skipped=0)
 sys.path.insert(0,str(root/'frozen-final-protocol/model'));from artifact_store import inspect
 for phase,n in [('fixture',27),('local',29)]:
  state=inspect(root/'model'/phase);assert state['status']=='COMPLETE' and len(state['artifacts'])==n and not state['invalid'] and not state['pending'] and not state['unreceipted']
 ref=read('model/pending-reference-review.json');answer=read('model/pending-answer-review.json');assert ref['status']==answer['status']=='PENDING_BY_USER_DECISION' and len(ref['rows'])==len(answer['rows'])==6 and ref['reviewer'] is answer['reviewer'] is None and not answer['quality_accepted']
 for row in answer['rows']:assert set(row['judgment'].values())=={None}
 capture=read('captures/receipt.json');assert capture['application_source']==source and capture['selected_raw_pngs']==12
 for row in capture['selected']:
  raw=(root/'captures'/row['name']).read_bytes();assert sha(raw)==row['sha256'] and row['visually_inspected'] and struct.unpack('>II',raw[16:24])==(row['width'],row['height'])
 fresh=read('local/fresh-setup/report.json');assert fresh['application_source']==source and len(fresh['stages'])==8 and all(x['exit_code']==0 for x in fresh['stages']) and fresh['smoke']['stored_mock_dispatch_calls']==1 and fresh['production_assets_sha256']==read('local/build/assets.json')
 assert all(x['removed'] for x in read('local/fresh-setup/cleanup.json')['exact_task_roots']) and read('local/fresh-setup/cleanup.json')['generated_credentials_and_databases_removed']
 cleanup=read('cleanup/envelope-fixture-cleanup-partial.json');assert len(cleanup['exact_roots'])==8 and all(x['removed'] for x in cleanup['exact_roots']) and read('cleanup/envelope-stale-cleanup.json')['removed']
 print(json.dumps(dict(application_source=source,assessed_tree=binding['assessed_tree'],payload_hashes=len(manifest['files_sha256']),baseline_failed=3,fixed_local_passed=3,hosted_jobs=11,hosted_source_guards=11,artifact_archive_receipts=7,malformed_envelope_cases_per_selected_suite=3,preserved_cutoff_cases_per_selected_suite=3,local_protocol_groups=6,selected_inspected_captures=12,actual_model_calls_retained=6,independent_bilingual_review='PENDING_BY_USER_DECISION',images='HOLD/HOLD',production_acceptance=False,scope='Offline retained-Git/hash/XML/JSON/PNG-header/fixture-signature/store consistency only. No new API/worker/receiver/SQL/model/browser/CI/build/scan or independent trust,quality,accessibility or production acceptance.')))

if __name__=='__main__':main()
