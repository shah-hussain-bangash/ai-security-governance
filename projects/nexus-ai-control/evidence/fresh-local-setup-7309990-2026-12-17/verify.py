"""Offline retained-evidence consistency only; no application/setup/network execution."""
from pathlib import Path
import argparse,hashlib,json,subprocess,sys
if sys.flags.optimize:raise SystemExit('Run without -O')
p=argparse.ArgumentParser();p.add_argument('--application-checkout',type=Path);args=p.parse_args();r=Path(__file__).resolve().parent;sha=lambda x:hashlib.sha256(x).hexdigest();m=json.loads((r/'manifest.json').read_bytes())
for n,h in m['files_sha256'].items():assert sha((r/n).read_bytes())==h,n
s=json.loads((r/'setup-report.json').read_bytes());d=json.loads((r/'dependency-checks.json').read_bytes());p=json.loads((r/'protocol.json').read_bytes());dp=json.loads((r/'dependency-protocol.json').read_bytes());c=json.loads((r/'cleanup.json').read_bytes());b=json.loads((r/'source-binding.json').read_bytes())
assert s['application_source']==d['application_source']==p['application_source']==b['application_source']==m['application_source']=='7309990cb39bea01586ea3fa5651871504814d56' and s['source_tree']==b['source_tree']=='fadf8fcc7ac5d3411619328f1faee2bf5fbbb0b9'
assert len(s['stages'])==8 and all(x['exit_code']==0 for x in s['stages']) and s['smoke']['passed'] and s['smoke']['self_approval_denied'] and s['smoke']['independent_review'] and s['smoke']['stored_mock_dispatch_calls']==s['smoke']['dispatch_attempts']==1 and s['smoke']['schema']==12 and s['smoke']['live_model_calls']==0
assert d['pip_check']['passed'] and d['fresh_tracked_source_unchanged'] and d['fresh_asset_count']==len(s['production_assets_sha256'])==14 and d['audit_status'] in ['COMPLETED_WITH_FINDINGS','COMPLETED_NO_REPORTED_FINDINGS'] and sha((r/'npm-audit.json').read_bytes())==d['raw_report_sha256']
assert json.loads((r/'npm-audit.json').read_bytes())['metadata']==d['metadata'] and c['removed'] and c['reparse_points']==0 and p['written_before_execution'] and dp['written_before_execution']
assert p['runner_sha256']==sha((r/'setup-runner.py').read_bytes()) and dp['runner_sha256']==sha((r/'dependency-check-runner.py').read_bytes())
checked=False
if args.application_checkout:
 a=args.application_checkout.resolve()
 def git(*x):return subprocess.check_output(['git','-c','safe.directory='+a.as_posix(),*x],cwd=a)
 for n,h in b['runtime_subtrees'].items():assert git('rev-parse','HEAD:'+n).decode().strip()==h
 for n,h in b['files_sha256_lf'].items():assert sha(git('show','HEAD:'+n).replace(b'\r\n',b'\n'))==h
 checked=True
print(json.dumps(dict(application_source=m['application_source'],payload_hashes=len(m['files_sha256']),setup_stages_passed=8,source_binding_checked=checked,expected_mock_calls=1,pip_check='passed',npm_audit=d['metadata']['vulnerabilities'],assets=14,assets_equal_captured_build=d['fresh_production_assets_match_current_captured_build'],cleanup_verified=True,images='HOLD/HOLD',gates_unaccepted=14,independent_bilingual_review='PENDING BY USER DECISION',production_acceptance=False)))
