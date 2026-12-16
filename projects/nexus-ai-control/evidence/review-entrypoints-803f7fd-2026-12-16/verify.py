"""Read-only offline consistency checks; no installs,network,app/database/model calls."""
from pathlib import Path,PurePosixPath
import argparse,collections,hashlib,json,os,re,subprocess,xml.etree.ElementTree as E
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--security',type=Path,required=True);p.add_argument('--application',type=Path,required=True);p.add_argument('--bundle',type=Path,default=Path(__file__).resolve().parent);a=p.parse_args();sec=a.security.resolve();app=a.application.resolve();bundle=a.bundle.resolve();sha=lambda b:hashlib.sha256(b).hexdigest();env=dict(os.environ,GIT_OPTIONAL_LOCKS='0',GIT_TERMINAL_PROMPT='0')
def git(repo,*args):return subprocess.check_output(['git','-c','safe.directory='+repo.as_posix(),'-c','core.longpaths=true',*args],cwd=repo,env=env)
def path_ok(n):
 q=PurePosixPath(n);assert not q.is_absolute() and '..' not in q.parts and '\\' not in n and '\x00' not in n,n
def blob(commit,path):
 assert re.fullmatch('[a-f0-9]{40}',commit);path_ok(path);return git(sec,'show',commit+':'+path)
def data(b):return json.loads(b)
assert bundle.is_relative_to(sec)
manifest=data((bundle/'manifest.json').read_bytes());inventory=data((bundle/'inventory.json').read_bytes());source=inventory['application_source'];assert source==manifest['application_source']=='803f7fdd43eeca3b5c345f15d3b7f9fc6a8750be'
actual={x.relative_to(bundle).as_posix() for x in bundle.rglob('*') if x.is_file() and x.name!='manifest.json'};assert actual==set(manifest['files_sha256'])
for n,h in manifest['files_sha256'].items():
 path_ok(n);q=(bundle/n).resolve();assert q.is_relative_to(bundle) and not q.is_symlink() and sha(q.read_bytes())==h,n
assert git(app,'rev-parse',source+'^{tree}').decode().strip()==inventory['assessed_tree']
for n,h in inventory['product_subtrees'].items():assert git(app,'rev-parse',source+':'+n).decode().strip()==git(app,'rev-parse','HEAD:'+n).decode().strip()==h
for n,h in inventory['source_root_files_sha256_lf'].items():
 path_ok(n);assert sha(git(app,'show',source+':'+n).replace(b'\r\n',b'\n'))==sha(git(app,'show','HEAD:'+n).replace(b'\r\n',b'\n'))==h
allowed=lambda n:n=='README.md' or n.startswith('docs/')
for names in [git(app,'diff','--name-only',source,'HEAD').decode().splitlines(),git(app,'diff','--name-only','HEAD').decode().splitlines(),git(app,'ls-files','--others','--exclude-standard').decode().splitlines()]:assert all(allowed(n) for n in names),names
assert re.search(rb'^CURRENT_SCHEMA = 12\s*$',git(app,'show',source+':backend/nexus/db.py'),re.M) and data(git(app,'show',source+':package.json'))['version']==inventory['console']=='0.16.2'
for ref in inventory['required_stack_ancestors']:assert subprocess.run(['git','-c','safe.directory='+app.as_posix(),'merge-base','--is-ancestor',ref,source],cwd=app,env=env,capture_output=True).returncode==0
reference=inventory['pr119_regression'];original=(bundle/'pr119-regression-original.py').read_bytes();assert hashlib.sha1(b'blob '+str(len(original)).encode()+b'\0'+original).hexdigest()==reference['original_git_blob_sha'];assert sha(original.replace(b'\r\n',b'\n'))==sha(git(app,'show',source+':'+reference['path']).replace(b'\r\n',b'\n'))==reference['canonical_sha256']
packets={};payload_files=0
for spec in inventory['packets']:
 raw=blob(spec['commit'],spec['folder']+'/manifest.json');assert sha(raw)==spec['manifest_sha256'];m=data(raw);assert m['application_source']==source and len(m['files_sha256'])==spec['payload_file_count']
 for n,h in m['files_sha256'].items():assert sha(blob(spec['commit'],spec['folder']+'/'+n))==h,(spec['label'],n)
 packets[spec['label']]=spec;payload_files+=len(m['files_sha256'])
assert len(packets)==4 and payload_files==213
def get(label,path):
 spec=packets[label];return data(blob(spec['commit'],spec['folder']+'/'+path))
def junit(label,path):
 spec=packets[label];return E.fromstring(blob(spec['commit'],spec['folder']+'/'+path))
def counts(root):
 c={k:sum(int(x.get(k,0)) for x in root.iter('testsuite')) for k in ['tests','failures','errors','skipped']};c['passed']=c['tests']-c['failures']-c['errors']-c['skipped'];return c
ci=get('core','ci-completion.json');assert ci['source']==source and ci['tree']==inventory['assessed_tree'] and ci['run']['id']==49728489635 and ci['run']['head_sha']==source and ci['run']['conclusion']=='success' and ci['archive_hashes_verified']==7 and len(ci['job_source_guards'])==11
assert all(x['tree']==inventory['assessed_tree'] and x['checkout']==ci['actual_checkout'] and x['conclusion']=='success' for x in ci['job_source_guards'])
for path,c in inventory['ci_reports'].items():assert counts(junit('core',path))==ci['reports'][path]['counts']==c
for path in ['backend-tests-3.12/test-results.xml','backend-tests-3.14/test-results.xml','postgresql-tests/postgresql-ci-results.xml']:
 root=junit('core',path)
 for class_name,size in [('tests.test_dispatch_cutoff_atomicity',3),('tests.test_approval_dispatch_membership',2)]:
  cases=[c for c in root.iter('testcase') if c.get('classname')==class_name];assert len(cases)==size and all(c.find('failure') is None and c.find('error') is None and c.find('skipped') is None for c in cases)
for kind,folder,name in [('default','pilot-image-evidence','build-evidence.json'),('experimental','candidate-image-evidence','candidate-build-evidence.json')]:
 b=get('core',folder+'/'+name);scan=get('core',folder+'/vulnerabilities.json');spec=packets['core'];assert b['source_revision']==ci['actual_checkout'] and ci['images'][kind]==inventory['images'][kind]
 for file,key in [('vulnerabilities.json','scan_sha256'),('sbom.syft.json','sbom_sha256')]:assert sha(blob(spec['commit'],spec['folder']+'/'+folder+'/'+file))==b[key]==ci['images'][kind][key]
 assert dict(collections.Counter(x['vulnerability']['severity'] for x in scan['matches']))==b['matches_by_severity']==ci['images'][kind]['findings'];checks=get('core',folder+'/governed-image-acceptance.json');assert checks['passed'] and len(checks['checks'])==21 and all(x['passed'] for x in checks['checks'])
assert ci['images']['default']['findings']==dict(High=58,Medium=68,Low=14,Negligible=55,Unknown=2) and ci['images']['experimental']['findings']==dict(Medium=184,Low=6)
ai=get('core','ai/measurement-summary.json');assert ai['application_source']==source and ai['actual_model_calls']==ai['fixture_dispatches']==6 and ai['actual_controls']==36 and ai['fixture_controls']==35 and not ai['quality_accepted']
for key in ['grounding_score','citation_correctness_score','model_refusal_rate','qualified_reviewer','independently_reviewed_reference_labels']:assert ai[key] is None
screens=get('core','screenshots/receipt.json');assert screens['application_source']==source and len(screens['selected_sha256'])==8 and len(screens['production_assets_sha256'])==14
for n,h in screens['selected_sha256'].items():assert sha(git(app,'show','HEAD:docs/evidence/dispatch-cutoff-803f7fd-captures-2026-12-16/'+n))==h
local=get('core','local/reports.json');assert local['reports']['baseline-postgresql']['counts']['failures']==1 and local['reports']['ui-initial']['counts']['failures']==1 and local['reports']['ui-probe-error']['counts']['failures']==1 and local['reports']['ui-reviewed']['counts']['passed']==14
stale=get('stale','validation.json');assert stale['counts']==dict(tests=4,passed=4,failures=0,errors=0,skipped=0) and stale['initial_counts']['passed']==2 and stale['initial_counts']['failures']==1 and stale['initial_unexecuted']==1
for c in stale['cases']:assert [x['status'] for x in c['cancel_confirmation_attempts']]==[409,200] and c['purchase_results']==c['purchase_attempts']==0
restart=get('restart','validation.json');assert restart['counts']==dict(tests=1,passed=1,failures=0,errors=0,skipped=0) and restart['case']['purchase_attempts_before_after']==[1,1] and restart['case']['stored_business_rows_byte_for_row_unchanged']
crash=get('crash','validation.json');assert crash['counts']==dict(tests=1,passed=1,failures=0,errors=0,skipped=0);f=crash['case'];assert [x['method'] for x in f['receiver_http_requests']]==['POST','GET'] and f['receiver_effect_rows']==f['execution_attempts']==1 and f['receiver_rows_before_sha256']==f['receiver_rows_after_sha256'] and not f['clock_database_lease_worker_auth_patched'] and f['natural_lease_observations'][-1]['wall_epoch']>f['original_lease_epoch']
for label in ['stale','restart','crash']:assert get(label,'cleanup.json')['owned_fixture_root_removed']
snapshot=data((bundle/'preassembly-remote-review.json').read_bytes());assert snapshot['testing_archived'] and all(not x['merged'] and x['state']=='open' for x in snapshot['pulls'].values())
status=data((bundle/'ci-status-recheck.json').read_bytes());assert status['application_source']==source and status['run']['id']==49728489635 and status['run']['conclusion']=='success' and len(status['jobs'])==11 and all(x['conclusion']=='success' for x in status['jobs'])
assert inventory['image_adoption']==dict(default='HOLD',experimental='HOLD') and inventory['independent_bilingual_review']=='PENDING_BY_USER_DECISION' and not inventory['production_acceptance']
print(json.dumps(dict(application_source=source,assessed_tree=inventory['assessed_tree'],bundle_files_verified=len(actual),pinned_packets=4,payload_file_hashes_verified=payload_files,original_packet_manifests_verified=4,retained_ci_source_guards=11,retained_ci_archive_receipts=7,new_archive_downloads=0,source_schema=12,console='0.16.2',preserved_stack_ancestors=3,pr119_canonical_regression_preserved=True,selected_app_screenshot_hashes=8,product_inputs_unchanged=True,new_runtime_ci_image_model_runs=0,independent_bilingual_review='PENDING',image_adoption=inventory['image_adoption'],production_acceptance=False,scope='Unsigned offline source/metadata/hash consistency. File counts are not test totals. No network,app/database/receiver/model execution or independent acceptance;remote state is only the dated preassembly snapshot. Original CI ZIP verification is retained receipt evidence,not a new download or recomputation of archive bytes.')))
