"""Pinned offline reviewer audit;no network,tests,branch merges or deployment."""
from pathlib import Path
import argparse,ast,hashlib,itertools,json,subprocess,xml.etree.ElementTree as E
p=argparse.ArgumentParser();p.add_argument('--application',required=True);p.add_argument('--security',required=True);p.add_argument('--packet',required=True);z=p.parse_args();app=Path(z.application).resolve();sec=Path(z.security).resolve();packet=Path(z.packet).resolve();sha=lambda b:hashlib.sha256(b).hexdigest();git=lambda repo,*a:subprocess.check_output(['git','-c','safe.directory='+repo.as_posix(),'-c','core.longpaths=true',*a],cwd=repo)
def data(n):return json.loads((packet/n).read_bytes())
m=data('manifest.json')
for n,h in m['files_sha256'].items():assert (packet/n).resolve().is_relative_to(packet.resolve()) and sha((packet/n).read_bytes())==h,n
a=data('analysis.json');r=data('release-manifest.json');source=a['application_source'];assert source==m['application_source']==r['application_source'] and git(app,'rev-parse',source+'^{tree}').decode().strip()==a['source_tree']==r['source_tree'];ancestors=set(git(app,'rev-list',source).decode().splitlines());sets={}
for row in a['pr_matrix']:
 assert row['state']=='open' and not row['merged'] and (row['head'] in ancestors)==row['head_is_product_ancestor']==(row['number']!=119);sets[row['number']]={x['path'] for x in row['files']}
 if row['number']!=119:assert {x.split('\t')[-1] for x in git(app,'diff','--name-status',row['base_sha'],row['head']).decode().splitlines()}==sets[row['number']]
assert [dict(pulls=[x,y],paths=sorted(sets[x]&sets[y]),count=len(sets[x]&sets[y])) for x,y in itertools.combinations(sets,2)]==a['overlaps']
original={x['path']:x for x in data('pr119-original-files.json')['files']}
for n,f in original.items():raw=f['content'].encode();assert hashlib.sha1(b'blob '+str(len(raw)).encode()+b'\0'+raw).hexdigest()==f['blob_sha']
def guard(text):
 module=ast.parse(text);run=next(x for x in module.body if isinstance(x,ast.FunctionDef) and x.name=='run_once');node=next(x for x in ast.walk(run) if isinstance(x,ast.If) and ast.unparse(x.test)=="candidate.decision == 'require_approval'");parts=[x for x in node.body if isinstance(x,ast.Assign) and any(isinstance(t,ast.Name) and t.id in ['reviewer','valid'] for t in x.targets)];assert len(parts)==3;return '\n'.join(ast.dump(x,include_attributes=False) for x in parts[-2:])
test='backend/tests/test_approval_dispatch_membership.py';worker='backend/nexus/worker.py';assert git(app,'show',source+':'+test).replace(b'\r\n',b'\n')==original[test]['content'].encode().replace(b'\r\n',b'\n');assert guard(git(app,'show',source+':'+worker).decode())==guard(original[worker]['content']);assert sha(guard(original[worker]['content']).encode())==a['pr119_port']['canonical_guard_ast_sha256'];assert not git(app,'ls-tree','--name-only',a['pr_matrix'][2]['head'],'--',test).strip()
check=a['worker_text_check']
for n,h in check['input_sha256'].items():assert sha((packet/n).read_bytes())==h
q=subprocess.run(['git','merge-file','-p','--diff3',str(packet/'stack118-worker.txt'),str(packet/'base-worker.txt'),str(packet/'pr119-worker.txt')],cwd=packet,capture_output=True);assert q.returncode==check['exit_code']==0 and q.stdout.count(b'<<<<<<<')==0 and sha(q.stdout)==check['output_sha256'] and q.stdout==(packet/'text-merge-result.txt').read_bytes()
ci_raw=git(sec,'show',r['source_ci_security_revision']+':'+r['source_ci_path']);assert sha(ci_raw)==r['source_ci_record_sha256'];ci=json.loads(ci_raw);assert ci['source']==source and ci['tree']==r['source_tree'] and ci['actual_checkout']==r['ci_actual_checkout'] and ci['images']==r['images']
live=data('live-ci.json');current=next(x for x in live['runs'] if x['run']['id']==49277467252);old=next(x for x in live['runs'] if x['run']['id']==47774681432);assert current['run']['head_sha']==source and old['run']['head_sha']==a['pr_matrix'][2]['head']
for x in [current,old]:assert x['run']['conclusion']=='success' and len(x['jobs'])==11 and all(j['conclusion']=='success' for j in x['jobs'])
assert {j['id'] for j in current['jobs']}=={j['job_id'] for j in ci['job_source_guards']} and all(j['tree']==r['source_tree'] and j['checkout']==r['ci_actual_checkout'] for j in ci['job_source_guards'])
path='projects/nexus-ai-control/evidence/expiry-guidance-6a9e50b-2026-12-14/backend-tests-3.14/test-results.xml';root=E.fromstring(git(sec,'show',r['security_review_snapshot']+':'+path))
for name,needle,count in [('original_pr119','test_approved_request_blocks_if_reviewer_loses_eligibility',2),('extended_revalidation','test_flagship_dispatch_revalidation_never_reaches_reference_effect',11)]:
 rows=[dict(name=x.get('name'),classname=x.get('classname'),passed=all(x.find(k) is None for k in ['failure','error','skipped'])) for x in root.iter('testcase') if needle in x.get('name','')];assert len(rows)==count and all(x['passed'] for x in rows) and rows==a['existing_current_source_report_cases'][name]
for n,h in r['dependency_inputs_sha256'].items():assert sha(git(app,'show',source+':'+n))==h
for n,t in r['product_subtrees'].items():assert git(app,'rev-parse','HEAD:'+n).decode().strip()==t==git(app,'rev-parse',source+':'+n).decode().strip()
assert git(app,'diff','--name-only','e2835ac',source,'--',*r['product_subtrees']).decode().splitlines()==a['product_file_changes_since_e2835ac']
cat=data('evidence-catalog.json');hashes=0
for row in cat['packets']:
 raw=git(sec,'show',row['security_revision']+':'+row['path']+'/manifest.json');assert sha(raw)==row['manifest_sha256'];manifest=json.loads(raw);assert manifest['application_source']==row['application_source']
 for n,h in manifest['files_sha256'].items():assert sha(git(sec,'show',row['security_revision']+':'+row['path']+'/'+n))==h;hashes+=1
assert hashes==cat['retained_file_hashes_verified']==169
roadmap=data('roadmap-check.json');assert roadmap['prepared_existing_environment_attempt']['exit_code']==0 and not roadmap['prepared_existing_environment_attempt']['dependency_install_or_upgrade'] and roadmap['initial_host_interpreter_attempt']['exit_code']==1
for n,h in roadmap['generated_files_sha256'].items():assert sha(git(app,'show',r['documentation_review_snapshot']+':'+n).replace(b'\r\n',b'\n'))==h
assert r['schema']==12 and r['console']=='0.16.2' and not r['roadmap_source_states']['production_ready'] and r['roadmap_source_states']['accepted_by_default']==0 and r['risk_acceptance'] is None and r['image_adoption']==dict(default='HOLD',experimental='HOLD') and r['independent_bilingual_review']=='PENDING_BY_USER_DECISION'
print(json.dumps(dict(audit='PASSED',application_source=source,packet_hashes_verified=len(m['files_sha256']),retained_packet_file_hashes_verified=169,stack_heads_preserved=3,original_pr119_guard_test_match=True,original_worker_text_check_clean=True,current_report_original_cases=2,current_report_extended_cases=11,current_ci_jobs=11,historical_pr118_ci_jobs=11,roadmap_matches_source=True,new_product_tests=0,new_ci_image_model_runs=0,both_images='HOLD',scope='Pinned offline graph/source/report/manifest audit;no new runtime test,full-stack semantic merge,independent review,adoption or production acceptance.')))
