"""Offline setup/source consistency audit; does not install or execute procurement."""
from pathlib import Path
import argparse,hashlib,json,subprocess
q=argparse.ArgumentParser();q.add_argument('packet');q.add_argument('--application',required=True);args=q.parse_args();p=Path(args.packet).resolve();app=Path(args.application).resolve();sha=lambda b:hashlib.sha256(b).hexdigest()
def git(*a):return subprocess.check_output(['git','-c','safe.directory='+app.as_posix(),'-c','core.longpaths=true',*a],cwd=app)
def data(n):return json.loads((p/n).read_bytes())
m=data('manifest.json');report=data('setup-report.json');dep=data('dependency-checks.json');v=data('validation.json');protocol=data('protocol.json');source=protocol['application_source'];assert source==m['application_source']==report['application_source']==dep['application_source']==v['application_source']=='6a9e50b14fcffe078f38d75bd3813ed90d6a4b44'
assert len(m['files_sha256'])==(10 if dep['audit_status']=='BLOCKED' else 11)
for n,h in m['files_sha256'].items():
 f=(p/n).resolve();assert f.parent==p and sha(f.read_bytes())==h,n
assert report['source_tree']==protocol['source_tree']==v['source_tree']==git('rev-parse',source+'^{tree}').decode().strip()
assert len(report['stages'])==v['setup_stages_passed']==8 and v['setup_stages_failed']==0 and all(s['exit_code']==0 for s in report['stages'])
assert [s['name'] for s in report['stages']]==['local_source_clone','exact_source_checkout','fresh_python_environment','documented_npm_setup','fresh_environment_api_governance_smoke','installed_runtime_versions','python_version','node_version']
assert sha((p/'setup-runner.py').read_bytes())==protocol['runner_sha256']==v['setup_runner_sha256'] and protocol['protocol_written_before_execution']
for n,k in [('protocol.json','protocol_sha256'),('setup-report.json','setup_report_sha256'),('dependency-checks.json','dependency_checks_sha256'),('dependency-check-runner.py','dependency_runner_sha256')]:assert sha((p/n).read_bytes())==v[k]
assert report['requirements_sha256']==sha(git('show',source+':backend/requirements.txt').replace(b'\r\n',b'\n'))
assert report['frontend_lock_sha256']==dep['frontend_lock_sha256_lf']==sha(git('show',source+':frontend/package-lock.json').replace(b'\r\n',b'\n'))
for n,h in protocol['dependencies_sha256'].items():assert sha(git('show',source+':'+n))==h,n
for n,h in protocol['runtime_subtrees'].items():assert git('rev-parse','HEAD:'+n).decode().strip()==h==git('rev-parse',source+':'+n).decode().strip(),n
smoke=report['smoke'];assert smoke['passed'] and smoke['schema']==12 and smoke['local_users']==3 and smoke['anonymous_denied'] and smoke['self_approval_denied'] and smoke['independent_review'] and smoke['dispatch_attempts']==smoke['stored_mock_dispatch_calls']==1 and smoke['live_model_calls']==0
assert set(smoke['audit_events'])=={'policy.require_approval','approval.required','approval.approved','execution.started','execution.verified'}
assert dep['pip_check']['passed'] and dep['pip_check']['exit_code']==0 and dep['fresh_tracked_source_unchanged']
if dep['audit_status']=='BLOCKED':assert not (p/'npm-audit.json').exists() and dep['raw_response_published'] is False
else:
 assert sha((p/'npm-audit.json').read_bytes())==dep['raw_report_sha256'];raw=data('npm-audit.json');assert raw['metadata']==dep['metadata'] and set(raw['vulnerabilities'])=={f['package'] for f in dep['finding_records']}
 if dep['audit_status']=='COMPLETED_NO_REPORTED_FINDINGS':assert dep['metadata']['vulnerabilities']['total']==0 and not raw['vulnerabilities'] and dep['npm_audit_exit_code']==0
 else:assert all(f['status'].startswith('OPEN;') for f in dep['finding_records'])
receipt=json.loads(git('show','HEAD:'+v['asset_receipt_application_path']));assert receipt['application_source']==source and report['production_assets_sha256']==receipt['production_assets_sha256'] and len(report['production_assets_sha256'])==dep['fresh_asset_count']==v['fresh_asset_hashes_verified']==14 and dep['fresh_production_assets_match_previous_local_build']
cleanup=data('cleanup.json');assert cleanup['count']==3 and cleanup['generated_checkout_credentials_and_databases_removed'] and set(cleanup['removed_task_owned_roots'])=={'checkout','pip-cache','npm-cache'}
assert m['production_acceptance'] is v['production_acceptance'] is False and m['risk_acceptance'] is None and m['image_adoption']=={'default':'HOLD','experimental':'HOLD'} and v['independent_review']=='PENDING'
print(json.dumps(dict(audit='PASSED',application_source=source,packet_hashes=len(m['files_sha256']),command_stages_passed=8,failed_stages=0,pip_check='PASSED',npm_status=dep['audit_status'],asset_hashes=14,scope='Offline hash/source/retained-observation audit. No install,setup,UI/model/image run,independent attestation or production acceptance. Cleanup/order are runner observations,not proven by hashes.')))
