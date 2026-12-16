"""Offline pinned source/evidence consistency; Python/Git only, no installs or runtime calls."""
from pathlib import Path
import argparse,hashlib,json,subprocess,sys,xml.etree.ElementTree as E
sys.dont_write_bytecode=True

def main():
 p=argparse.ArgumentParser();p.add_argument('--security',required=True,type=Path);p.add_argument('--application',required=True,type=Path);a=p.parse_args();sec=a.security.resolve();app=a.application.resolve();folder='projects/nexus-ai-control/evidence/review-entrypoints-b1446b7-2026-12-16';root=sec/folder;sha=lambda b:hashlib.sha256(b).hexdigest();git=lambda repo,*args:subprocess.check_output(['git','-c','safe.directory='+repo.as_posix(),'-c','core.longpaths=true',*args],cwd=repo);read=lambda n:json.loads((root/n).read_bytes())
 m=read('manifest.json');assert {p.relative_to(root).as_posix() for p in root.rglob('*') if p.is_file() and p.name!='manifest.json'}==set(m['files_sha256'])
 for n,h in m['files_sha256'].items():
  path=root/n;assert not Path(n).is_absolute() and '..' not in Path(n).parts and path.resolve().is_relative_to(root) and not path.is_symlink();assert sha(path.read_bytes())==h==sha(git(sec,'show','HEAD:'+folder+'/'+n))
 inventory=read('inventory.json');source=inventory['application_source'];assert source=='b1446b761433e6b5e4e0bcd75f51127e37aa7c4b';assert git(app,'rev-parse',source+'^{tree}').decode().strip()==inventory['assessed_tree']
 total=0
 for spec in inventory['packets']:
  raw=git(sec,'show',spec['commit']+':'+spec['folder']+'/manifest.json');assert sha(raw)==spec['manifest_sha256'];packet=json.loads(raw);assert packet['application_source']==source and len(packet['files_sha256'])==spec['payload_file_count']
  for n,h in packet['files_sha256'].items():
   assert not Path(n).is_absolute() and '..' not in Path(n).parts;assert sha(git(sec,'show',spec['commit']+':'+spec['folder']+'/'+n))==h==sha(git(sec,'show','HEAD:'+spec['folder']+'/'+n))
  total+=len(packet['files_sha256'])
 assert len(inventory['packets'])==8 and total==inventory['packet_payload_entries']
 assert len(inventory['review_aids'])==1
 aid_total=0
 for spec in inventory['review_aids']:
  raw=git(sec,'show',spec['commit']+':'+spec['folder']+'/manifest.json');assert sha(raw)==spec['manifest_sha256'];aid=json.loads(raw);assert aid['application_source']==source and len(aid['files_sha256'])==spec['payload_file_count']
  for n,h in aid['files_sha256'].items():
   assert not Path(n).is_absolute() and '..' not in Path(n).parts;assert sha(git(sec,'show',spec['commit']+':'+spec['folder']+'/'+n))==h==sha(git(sec,'show','HEAD:'+spec['folder']+'/'+n))
  aid_total+=len(aid['files_sha256'])
 assert aid_total==10

 for n,h in inventory['runtime_subtrees'].items():assert git(app,'rev-parse','HEAD:'+n).decode().strip()==h==git(app,'rev-parse',source+':'+n).decode().strip()
 for n,h in inventory['root_input_sha256_lf'].items():assert sha(git(app,'show','HEAD:'+n).replace(b'\r\n',b'\n'))==h
 for ancestor in inventory['required_stack_ancestors']:assert subprocess.run(['git','-c','safe.directory='+app.as_posix(),'merge-base','--is-ancestor',ancestor,source],cwd=app,capture_output=True).returncode==0
 port=inventory['pr119_regression'];assert sha(git(app,'show',source+':'+port['path']).replace(b'\r\n',b'\n'))==port['canonical_sha256']
 sys.path.insert(0,str(root));from operator_source_review import review
 assert review(app,source)==read('operator-claims.json')
 core=sec/inventory['packets'][0]['folder'];ci=json.loads((core/'ci-completion.json').read_bytes());assert ci['source']==source and ci['run']['id']==49746730370 and ci['run']['conclusion']=='success' and len(ci['job_source_guards'])==11 and ci['archive_hashes_verified']==7
 for name in ['backend-tests-3.12/test-results.xml','backend-tests-3.14/test-results.xml','postgresql-tests/postgresql-ci-results.xml']:
  cases=[x for x in E.parse(core/name).iter('testcase') if 'test_dispatch_cutoff_atomicity' in x.get('classname','')];assert len(cases)==3 and all(x.find('failure') is None and x.find('error') is None and x.find('skipped') is None for x in cases)
 for kind in ['default','experimental']:assert ci['images'][kind]['source_revision']==ci['actual_checkout']
 ai=json.loads((sec/inventory['packets'][2]['folder']/'measurement-summary.json').read_bytes());assert ai['actual_model_calls']==6 and ai['actual_pipeline_controls']==36 and not ai['quality_accepted'] and ai['qualified_reviewer'] is None and ai['independently_reviewed_reference_labels'] is None
 dark=json.loads((sec/inventory['packets'][3]['folder']/'observations.json').read_bytes());assert dark['selected_points']==16 and dark['comparisons']==48 and not dark['wcag_conformance_accepted']
 supplemental=json.loads((sec/inventory['packets'][4]['folder']/'observations.json').read_bytes());assert len(supplemental['cases'])==6 and not supplemental['fairness_or_capacity_accepted'] and not supplemental['production_acceptance']
 for case in supplemental['cases']:
  assert case['stored_mock_effect_rows']==case['stored_mock_call_rows']==case['execution_claims']==1
  assert case['revocation_committed_while_dispatch_held'] is (case['workspace_relation']=='different')
 negative=json.loads((sec/inventory['packets'][5]['folder']/'observations.json').read_bytes());assert len(negative['cases'])==4 and not negative['production_acceptance'] and not negative['universal_exactly_once_accepted']
 for case in negative['cases']:
  assert case['stored_result_rows']==case['stored_call_rows']==case['execution_claims']==case['receiver_post_count']==1 and case['receiver_get_count']==2
  assert case['intermediate_status']=='outcome_unknown' and case['final_status']=='verified' and case['stored_receiver_sha256_before']==case['stored_receiver_sha256_after']
 ui=json.loads((sec/inventory['packets'][6]['folder']/'observations.json').read_bytes());assert len(ui['cases'])==4 and not ui['human_accessibility_accepted'] and not ui['production_acceptance'] and not ui['real_tls_receiver_exercised']
 for case in ui['cases']:
  assert case['first_reconcile_status']==200 and case['first_matched'] is False and case['intermediate_status']=='outcome_unknown' and case['final_status']=='verified'
  assert case['intermediate_uncertain_events']==2 and case['intermediate_verified_events']==0 and case['stored_result_rows']==case['stored_call_rows']==case['attempts']==1
 signing=json.loads((sec/inventory['packets'][7]['folder']/'observations.json').read_bytes())['case'];assert signing['stored_effects']==signing['stored_calls']==signing['execution_claims']==1 and signing['receiver_methods']==['POST','GET'] and signing['snapshot_untruncated']
 assert not signing['production_key_trust_accepted'] and not signing['receipt_contents_signed'] and not signing['audit_completeness_or_immutability_accepted'] and not signing['production_acceptance']
 assert inventory['image_adoption']==dict(default='HOLD',experimental='HOLD') and inventory['production_acceptance'] is False
 print(json.dumps(dict(application_source=source,pinned_payload_hashes=total,derivative_review_aid_hashes=aid_total,pinned_original_manifests=len(inventory['packets']),bundle_payload_hashes=len(m['files_sha256']),runtime_subtrees=8,operator_source_claims_match=True,preserved_dispatch_cutoff_cases_per_selected_suite=3,existing_ci_source_guards=11,retained_archive_receipts=7,independent_bilingual_review='PENDING_BY_USER_DECISION',image_adoption=inventory['image_adoption'],production_acceptance=False,scope='Unsigned offline retained-Git/hash/AST/report consistency. No new app/browser/receiver/model/CI/build/scan,archive redownload,PNG recomputation,semantic/human review or production acceptance. Packet-specific verifiers retain their separate dependency/scope requirements.')))

if __name__=='__main__':main()
