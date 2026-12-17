"""Read-only documentation/evidence consistency audit; does not run product tests."""
from pathlib import Path
import argparse,hashlib,json,re,subprocess,urllib.parse
parser=argparse.ArgumentParser();parser.add_argument('--app',type=Path,required=True);parser.add_argument('--security',type=Path,required=True);parser.add_argument('--receipt',type=Path,required=True);parser.add_argument('--live-ci',type=Path,required=True);parser.add_argument('--output',type=Path,required=True);a=parser.parse_args();app=a.app.resolve();sec=a.security.resolve();receipt=json.loads(a.receipt.read_bytes());live=json.loads(a.live_ci.read_bytes());sha=lambda b:hashlib.sha256(b).hexdigest();source=receipt['application_source']
def git(p,*args):return subprocess.check_output(['git','-c','safe.directory='+p.as_posix(),*args],cwd=p)
def blob(p,n,rev='HEAD'):return git(p,'show',rev+':'+n)
for n in ['backend','frontend','scripts','.github/workflows','infra']:assert git(app,'rev-parse','HEAD:'+n)==git(app,'rev-parse',source+':'+n)
assert set(git(app,'diff','--name-only','HEAD').decode().splitlines()).issubset(set(receipt['application_files']))
for n,h in receipt['canonical_markdown_sha256'].items():assert sha((app/n).read_bytes().replace(b'\r\n',b'\n'))==h,n
assert (app/'docs/FLAGSHIP_PURCHASE_WORKFLOW_HISTORY_2026_12_14.md').read_bytes().replace(b'\r\n',b'\n')==blob(app,'docs/FLAGSHIP_PURCHASE_WORKFLOW.md',receipt['application_base']).replace(b'\r\n',b'\n')
assert 'Earlier actual AI and bounded 8/2 and 16/4 burst measurements retain 1d45433, not a rerun' not in (app/'README.md').read_text(encoding='utf-8')
assert '| Review measured load limits | [Current approved-purchase bursts](acceptance/APPROVED_PURCHASE_BURST_2026_12_14.md)' in (app/'docs/README.md').read_text(encoding='utf-8')
guide=(app/'docs/FLAGSHIP_PURCHASE_WORKFLOW.md').read_text(encoding='utf-8');assert guide.count('Current assessed candidate')==0 and source in guide
assert "working-directory: backend" in blob(app,'.github/workflows/ci.yml',source).decode()
for n in ['test_flagship_purchase_workflow.py','test_business_reference.py','test_business_connector.py','test_business_sandbox.py','test_execution_completion_fence.py','test_execution_operational_evidence.py','test_approval_dispatch_membership.py']:assert (app/'backend/tests'/n).exists()
links=0
for n in receipt['application_files']:
 if 'HISTORY_' in n:continue
 for target in re.findall(r'\]\(([^)]+)\)',(app/n).read_text(encoding='utf-8')):
  u=urllib.parse.urlsplit(target.strip('<>'))
  if u.scheme or target.startswith('#'):continue
  path=((app/n).parent/urllib.parse.unquote(u.path)).resolve();assert path.is_relative_to(app) and path.exists(),(n,target);links+=1
assert links==receipt['local_links_checked']
packets={};base='projects/nexus-ai-control/evidence/'
for name in ['runtime-close-e15a012-2026-12-14','fresh-local-setup-e15a012-2026-12-14','procurement-recovery-e15a012-2026-12-14','worker-restart-e15a012-2026-12-14','native-shutdown-e15a012-2026-12-14','worker-exit-e15a012-2026-12-14','service-restart-e15a012-2026-12-14','approved-purchase-burst-e15a012-2026-12-14']:
 folder=base+name;m=json.loads(blob(sec,folder+'/manifest.json'));assert m.get('application_source',m.get('source'))==source,(name,list(m))
 hashes=m['files_sha256']
 for n,h in hashes.items():assert sha(blob(sec,folder+'/'+n))==h,(name,n)
 packets[name]=len(hashes)
ci=json.loads(blob(sec,base+'runtime-close-e15a012-2026-12-14/ci-completion.json'));assert ci['source']==source and ci['tree']=='58af09b5228540b5180465598ab1415ca08c9097' and ci['actual_checkout']=='d4e952369f22f63a24395e6e832b2e214e4d24ef';assert len(ci['job_source_guards'])==11
for j in ci['job_source_guards']:assert j['tree']==ci['tree'] and j['checkout']==ci['actual_checkout'] and j['conclusion']=='success'
assert live['run']['id']==49219699893 and live['application_source']==source and live['run']['conclusion']=='success' and len(live['jobs'])==11
assert {j['id'] for j in live['jobs']}=={j['job_id'] for j in ci['job_source_guards']} and all(j['conclusion']=='success' for j in live['jobs'])
for n in ['docs/evidence/runtime-close-e15a012-captures-2026-12-14/receipt.json','docs/evidence/worker-restart-e15a012-captures-2026-12-14/receipt.json','docs/acceptance/APPROVED_PURCHASE_BURST_2026_12_12.md','docs/acceptance/AI_REPLAY_ACCEPTANCE_2026_12_12.md']:assert blob(app,n)==blob(app,n,receipt['application_base'])
out={**receipt,'audit':'PASSED','canonical_documents_verified':len(receipt['application_files']),'local_links_verified':links,'immutable_packets_verified':packets,'immutable_packet_file_hashes_verified':sum(packets.values()),'source_guard_jobs_verified':11,'live_ci_metadata_sha256':sha(a.live_ci.read_bytes()),'product_inputs_unchanged':True,'historical_ai_and_burst_records_unchanged':True,'historical_workflow_copy_byte_identical_canonical':True,'new_product_tests':0,'new_ci_image_model_runs':0,'scope':'Read-only document/link/hash/source/CI metadata audit,not product-test or independent acceptance. Scan and model records retain their own source/date/scope; no finding disposition or gate closure.'};a.output.write_text(json.dumps(out,indent=2)+'\n',encoding='utf-8');print(json.dumps({k:out[k] for k in ['audit','canonical_documents_verified','local_links_verified','immutable_packet_file_hashes_verified','source_guard_jobs_verified','new_product_tests']}))
