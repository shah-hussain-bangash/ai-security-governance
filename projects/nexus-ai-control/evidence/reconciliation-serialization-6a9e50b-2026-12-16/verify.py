"""Offline source/report consistency audit; does not execute reconciliation tests."""
from pathlib import Path
import argparse,hashlib,json,subprocess,xml.etree.ElementTree as E
q=argparse.ArgumentParser();q.add_argument('--packet',required=True);q.add_argument('--application',required=True);a=q.parse_args();p=Path(a.packet).resolve();app=Path(a.application).resolve();sha=lambda b:hashlib.sha256(b).hexdigest()
def git(*args):return subprocess.check_output(['git','-c','safe.directory='+app.as_posix(),'-c','core.longpaths=true',*args],cwd=app)
def data(n):return json.loads((p/n).read_bytes())
m=data('manifest.json');v=data('validation.json');assert len(m['files_sha256'])==11 and m['application_source']==v['application_source']=='6a9e50b14fcffe078f38d75bd3813ed90d6a4b44'
for n,h in m['files_sha256'].items():
 f=(p/n).resolve();assert f.parent==p and sha(f.read_bytes())==h,n
assert git('rev-parse',v['application_source']+'^{tree}').decode().strip()==v['source_tree']
for n,h in v['source_files_sha256'].items():assert sha(git('show',v['application_source']+':'+n))==h,n
for n,h in v['product_subtrees'].items():assert git('rev-parse','HEAD:'+n).decode().strip()==h==git('rev-parse',v['application_source']+':'+n).decode().strip(),n
for label in ['baseline','corrected']:
 report=v['reports'][label];raw=(p/(label+'.xml')).read_bytes();assert sha(raw)==report['sanitized_report_sha256'];root=E.fromstring(raw)
 counts={k:sum(int(s.get(k,0)) for s in root.iter('testsuite')) for k in ['tests','failures','errors','skipped']};counts['passed']=counts['tests']-counts['failures']-counts['errors']-counts['skipped'];assert counts==report['counts']
 assert sha((p/(label+'-probe.py')).read_bytes())==report['probe_sha256'] and sha((p/(label+'-protocol.json')).read_bytes())==report['protocol_sha256']
 protocol=data(label+'-protocol.json');assert protocol['probe_sha256']==report['probe_sha256'] and protocol['protocol_written_before_execution']
 if label=='baseline':assert counts==dict(tests=2,failures=2,errors=0,skipped=0,passed=0) and all('TimeoutError' in c.find('failure').get('message','') for c in root.iter('testcase'))
 else:
  assert counts==dict(tests=2,failures=0,errors=0,skipped=0,passed=2);facts=[json.loads(n.get('value')) for n in root.iter('property') if n.get('name','').startswith('reconciliation_serialization.')];assert facts==v['cases']
by={f['first_lookup']:f for f in v['cases']};assert set(by)=={'matching','missing'}
for f in by.values():assert all(f[k] for k in ['second_write_observed_at_organization_admission','second_pending_while_first_lookup_held','second_lookup_not_entered_while_first_held','stored_business_rows_unchanged','original_audit_ids_preserved']) and f['first_response_status']==200 and f['final_status']=='verified' and f['stored_mock_calls']==f['execution_attempts']==1 and f['final_verification']['matched'] and f['final_verification']['reconciled'] and f['repeated_verified_reconcile_status']==409 and not f['repeated_verified_adds_lookup_or_audit']
assert by['matching']['second_response_status']==409 and by['matching']['second_response_code']=='NOT_UNKNOWN' and by['matching']['lookup_calls']==1 and by['matching']['reconciled_audit_statuses']==['verified']
assert by['missing']['first_response_outcome']=='outcome_unknown' and by['missing']['second_response_status']==200 and by['missing']['second_response_outcome']=='verified' and by['missing']['lookup_calls']==2 and by['missing']['reconciled_audit_statuses']==['outcome_unknown','verified']
assert data('cleanup.json')['count']==2 and v['new_product_fix'] is False and v['new_ci_build_scan_model_runs']==0 and v['production_acceptance'] is False and v['risk_acceptance'] is None and v['image_adoption']=={'default':'HOLD','experimental':'HOLD'}
print(json.dumps(dict(audit='PASSED',application_source=v['application_source'],packet_hashes=11,initial_probe=v['reports']['baseline']['counts'],corrected_protocol=v['reports']['corrected']['counts'],product_fix=False,scope='Offline consistency only. Initial scheduling TimeoutErrors are retained,not a confirmed stale-overwrite product bug. Corrected SQLite cases do not establish PostgreSQL/network/OS/load or qualified security/production acceptance.')))
