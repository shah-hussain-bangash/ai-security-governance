"""Unsigned packet/source consistency, not a test execution or approval."""
from pathlib import Path
import argparse,hashlib,json,subprocess
p=argparse.ArgumentParser();p.add_argument('--application-checkout');args=p.parse_args();root=Path(__file__).resolve().parent;sha=lambda b:hashlib.sha256(b).hexdigest()
m=json.loads((root/'manifest.json').read_bytes())
actual={x.relative_to(root).as_posix() for x in root.rglob('*') if x.is_file() and x.name!='manifest.json'}
assert actual==set(m['files_sha256'])
for name,h in m['files_sha256'].items():
 target=(root/name).resolve();assert root in target.parents and sha(target.read_bytes())==h
summary=json.loads((root/'summary.json').read_bytes());assert summary['final_counts']=={'tests':1,'failures':0,'errors':0,'skipped':0}
for label in ['initial','retry','final']:
 proto=json.loads((root/label/'protocol.json').read_bytes());run=json.loads((root/label/'run.json').read_bytes())
 assert sha((root/label/'probe.py').read_bytes())==proto['probe_sha256'] and sha((root/label/'protocol.json').read_bytes())==run['protocol_sha256']
 assert run['counts']['failures']==(0 if label=='final' else 1)
for case in summary['observations']:
 assert case['status']=='verified' and case['attempts']==case['stored_result_rows']==case['stored_call_rows']==1 and case['independent_approver'] and case['approval_binding_matches']
 assert ('execution.reconciled' in case['audit_events'])==(case['scenario']=='timeout_after_commit')
assert len(list((root/'captures').glob('*.png')))==4
if args.application_checkout:
 repo=Path(args.application_checkout).resolve();binding=proto['source_binding']
 def git(*x):return subprocess.check_output(['git','-c','safe.directory='+repo.as_posix(),'-c','core.longpaths=true',*x],cwd=repo)
 for n,h in binding['runtime_subtrees'].items():assert git('rev-parse','HEAD:'+n).decode().strip()==h
 for n,h in binding['files_sha256_lf'].items():assert sha(git('show','HEAD:'+n).replace(b'\r\n',b'\n'))==h
print(json.dumps({'files_verified':len(actual),'final_tests':1,'retained_failed_attempts':2,'source_binding_checked':bool(args.application_checkout),'production_acceptance':False}))
