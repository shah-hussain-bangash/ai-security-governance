"""Offline consistency of retained approved-burst evidence only."""
from pathlib import Path
import argparse,hashlib,json,subprocess,sys,xml.etree.ElementTree as E
if sys.flags.optimize:raise SystemExit('Run without -O')
p=argparse.ArgumentParser();p.add_argument('--application-checkout',type=Path);args=p.parse_args();r=Path(__file__).resolve().parent;sha=lambda x:hashlib.sha256(x).hexdigest();m=json.loads((r/'manifest.json').read_bytes())
for n,h in m['files_sha256'].items():assert sha((r/n).read_bytes())==h,n
o=json.loads((r/'observed.json').read_bytes());p=json.loads((r/'protocol.json').read_bytes());run=json.loads((r/'run.json').read_bytes());c=json.loads((r/'cleanup.json').read_bytes());b=json.loads((r/'source-binding.json').read_bytes());x=E.parse(r/'verified.xml');counts={k:sum(int(s.get(k,0)) for s in x.iter('testsuite')) for k in ['tests','failures','errors','skipped']}
assert o['application_source']==p['application_source']==run['application_source']==b['application_source']==m['application_source']=='7309990cb39bea01586ea3fa5651871504814d56' and o['source_tree']==b['source_tree']=='fadf8fcc7ac5d3411619328f1faee2bf5fbbb0b9'
assert counts==o['counts']==dict(tests=2,failures=0,errors=0,skipped=0) and run['exit_code']==0 and p['protocol_written_before_execution'] and sha((r/'protocol.json').read_bytes())==run['protocol_sha256'] and sha((r/'probe.py').read_bytes())==p['probe_sha256'] and sha((r/'runner.py').read_bytes())==o['runner_sha256'] and sha((r/'verified.xml').read_bytes())==o['junit_transform']['public_sha256']
facts=[json.loads(s.get('value')) for s in x.iter('property') if s.get('name','').startswith('approved_purchase_burst.')];assert facts==o['cases'] and [(f['actions'],f['worker_threads']) for f in facts]==[(8,2),(16,4)]
for f in facts:
 n=f['actions'];assert f['independent_approvals']==f['initial_queue']==n and f['initial_receiver_rows']==0 and f['final']['verified']==f['final']['actual_receiver_operations']==f['final']['actual_receiver_purchase_rows']==n and f['final']['claim_attempts_per_action']==1 and f['final']['exact_stored_arguments_receipts_and_audit_verified'] and f['final']['unexpected_action_failures']==0
 assert f['transport_counts']==dict(POST=n,GET=1) and f['before_reconciliation']==dict(verified=n-1,outcome_unknown=1,actual_receiver_purchase_rows=n) and sum(v['claims_completed'] for v in f['per_worker_claim_counts'])==n
 for k in ['submit_api_ms','decision_api_ms']:assert f['measurement'][k]['samples']==n and f['measurement'][k]['p95_nearest_rank']==f['measurement'][k]['max']
assert c['removed'] and c['reparse_points']==0 and not o['production_acceptance'];checked=False
if args.application_checkout:
 a=args.application_checkout.resolve()
 def git(*v):return subprocess.check_output(['git','-c','safe.directory='+a.as_posix(),*v],cwd=a)
 for n,h in b['runtime_subtrees'].items():assert git('rev-parse','HEAD:'+n).decode().strip()==h
 for n,h in b['files_sha256_lf'].items():assert sha(git('show','HEAD:'+n).replace(b'\r\n',b'\n'))==h
 checked=True
print(json.dumps(dict(application_source=m['application_source'],payload_hashes=len(m['files_sha256']),source_binding_checked=checked,cases_passed=2,failures=0,errors=0,skipped=0,warning_count=1,synthetic_purchases=24,GET_reconciliations=2,cleanup_verified=True,images='HOLD/HOLD',gates_unaccepted=14,independent_bilingual_review='PENDING BY USER DECISION',production_acceptance=False)))
