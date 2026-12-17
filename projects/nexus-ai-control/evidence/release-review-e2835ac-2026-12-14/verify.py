"""Read-only pinned release-review verification; no network,tests,merge or deployment."""
from pathlib import Path
import argparse,ast,hashlib,itertools,json,subprocess,tempfile,xml.etree.ElementTree as E
sha=lambda b:hashlib.sha256(b).hexdigest()
def git(repo,*args):return subprocess.check_output(['git','-c','safe.directory='+repo.as_posix(),*args],cwd=repo)
def guard(text):
 module=ast.parse(text);run=next(x for x in module.body if isinstance(x,ast.FunctionDef) and x.name=='run_once');node=next(x for x in ast.walk(run) if isinstance(x,ast.If) and ast.unparse(x.test)=="candidate.decision == 'require_approval'");parts=[x for x in node.body if isinstance(x,ast.Assign) and any(isinstance(t,ast.Name) and t.id in ['reviewer','valid'] for t in x.targets)];assert len(parts)==3;return '\n'.join(ast.dump(x,include_attributes=False) for x in parts[-2:])
def main():
 parser=argparse.ArgumentParser();parser.add_argument('--repository',type=Path,required=True);parser.add_argument('--security',type=Path,required=True);parser.add_argument('--packet',type=Path,required=True);args=parser.parse_args();repo=args.repository.resolve();security=args.security.resolve();packet=args.packet.resolve()
 def data(n):return json.loads((packet/n).read_bytes())
 m=data('manifest.json')
 for n,h in m['files_sha256'].items():
  p=(packet/n).resolve();assert p.is_relative_to(packet) and sha(p.read_bytes())==h,n
 a=data('analysis.json');release=data('release-manifest.json');source=a['application_source'];assert git(repo,'rev-parse','--is-shallow-repository').decode().strip()=='false';assert git(repo,'rev-parse',source+'^{tree}').decode().strip()==a['source_tree']==release['source_tree'];ancestors=set(git(repo,'rev-list',source).decode().splitlines());sets={}
 for row in a['pr_matrix']:
  assert (row['head'] in ancestors)==row['head_is_product_ancestor'] and row['state']=='open' and not row['merged'];sets[row['number']]={x['path'] for x in row['files']}
  if row['number']!=119:
   paths={x.split('\t')[-1] for x in git(repo,'diff','--name-status',row['base_sha'],row['head']).decode().splitlines()};assert paths==sets[row['number']] and row['head_is_product_ancestor']
 assert not next(x for x in a['pr_matrix'] if x['number']==119)['head_is_product_ancestor']
 actual=[dict(pulls=[x,y],paths=sorted(sets[x]&sets[y]),count=len(sets[x]&sets[y])) for x,y in itertools.combinations(sets,2)];assert actual==a['overlaps']
 originals={x['path']:x for x in data('pr119-original-files.json')['files']}
 for name,f in originals.items():
  raw=f['content'].encode();assert hashlib.sha1(b'blob '+str(len(raw)).encode()+b'\0'+raw).hexdigest()==f['blob_sha']
 test='backend/tests/test_approval_dispatch_membership.py';assert git(repo,'show',source+':'+test).replace(b'\r\n',b'\n')==originals[test]['content'].encode().replace(b'\r\n',b'\n');assert guard(git(repo,'show',source+':backend/nexus/worker.py').decode())==guard(originals['backend/nexus/worker.py']['content']);assert sha(guard(originals['backend/nexus/worker.py']['content']).encode())==a['pr119_port']['canonical_guard_ast_sha256']
 assert not git(repo,'ls-tree','--name-only',a['original_stack_text_compatibility']['stack_revision'],'--',test).strip()
 check=a['original_stack_text_compatibility'];mapping={'base-worker.txt':'base.py','stack118-worker.txt':'stack118.py','pr119-worker.txt':'pr119.py'}
 with tempfile.TemporaryDirectory(prefix='nexus-review-text-check-') as temp:
  root=Path(temp)
  for n,taskname in mapping.items():
   raw=(packet/n).read_bytes();assert sha(raw)==check['input_sha256'][taskname];(root/taskname).write_bytes(raw)
  q=subprocess.run(['git','merge-file','-p','--diff3',str(root/'stack118.py'),str(root/'base.py'),str(root/'pr119.py')],cwd=root,capture_output=True);assert q.returncode==check['exit_code']==0 and q.stdout.count(b'<<<<<<<')==0 and sha(q.stdout)==check['output_sha256'] and q.stdout==(packet/'text-merge-result.txt').read_bytes()
 ci=data('source-ci.json');live=data('live-ci.json');assert ci['source']==source and ci['tree']==a['source_tree'] and len(ci['job_source_guards'])==11 and ci['archive_hashes_verified']==7 and sha((packet/'source-ci.json').read_bytes())==release['source_ci_record_sha256']
 current=next(x for x in live['runs'] if x['run']['id']==49247258094);old=next(x for x in live['runs'] if x['run']['id']==47774681432)
 assert current['run']['head_sha']==source and old['run']['head_sha']=='624c4108751a5996d9b862e213bf625ebe1294a1'
 for row in [current,old]:assert row['run']['conclusion']=='success' and len(row['jobs'])==11 and all(x['conclusion']=='success' for x in row['jobs'])
 assert {x['id'] for x in current['jobs']}=={x['job_id'] for x in ci['job_source_guards']} and all(x['tree']==a['source_tree'] and x['checkout']==ci['actual_checkout'] for x in ci['job_source_guards'])
 root=E.fromstring(git(security,'show','5714f9403df9ab403cd1fb74cd4a5f7b018e77cd:projects/nexus-ai-control/evidence/operator-warning-e2835ac-2026-12-14/backend-tests-3.14/test-results.xml'))
 for name,needle,count in [('original_pr119','test_approved_request_blocks_if_reviewer_loses_eligibility',2),('extended_current_revalidation','test_flagship_dispatch_revalidation_never_reaches_reference_effect',11)]:
  rows=[dict(name=x.get('name'),classname=x.get('classname'),passed=all(x.find(k) is None for k in ['failure','error','skipped'])) for x in root.iter('testcase') if needle in x.get('name','')];assert len(rows)==count and all(x['passed'] for x in rows) and rows==a['current_source_existing_report_case_bindings'][name]
 for n,h in release['runtime_subtrees'].items():assert git(repo,'rev-parse',source+':'+n).decode().strip()==h
 for n,h in release['dependency_inputs_sha256'].items():assert sha(git(repo,'show',source+':'+n))==h
 assert release['image_adoption']==dict(default='HOLD',experimental='HOLD') and release['risk_acceptance'] is None and release['independent_bilingual_review']=='PENDING'
 print(json.dumps(dict(audit='PASSED',application_source=source,packet_file_hashes=len(m['files_sha256']),stack_ancestors_preserved=3,pr119_guard_test_match=True,worker_text_merge_clean=True,existing_original_regression_cases=2,existing_extended_revalidation_cases=11,new_product_tests=0,scope='Pinned local source/snapshot/retained-report audit,not a new runtime run,authorized merge,semantic-equivalence guarantee or independent/production acceptance.')))
if __name__=='__main__':main()
