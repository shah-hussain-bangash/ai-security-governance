"""Offline source/report consistency only; no purchases or capacity acceptance."""
from pathlib import Path
from collections import Counter
import argparse,hashlib,json,subprocess,xml.etree.ElementTree as E
q=argparse.ArgumentParser();q.add_argument('packet');q.add_argument('--application',required=True);q.add_argument('--security',required=True);args=q.parse_args();p=Path(args.packet).resolve();app=Path(args.application).resolve();sec=Path(args.security).resolve();sha=lambda b:hashlib.sha256(b).hexdigest()
def git(d,*a):return subprocess.check_output(['git','-c','safe.directory='+d.as_posix(),'-c','core.longpaths=true',*a],cwd=d)
def data(n):return json.loads((p/n).read_bytes())
m=data('manifest.json');assert len(m['files_sha256'])==8
for n,h in m['files_sha256'].items():
 f=(p/n).resolve();assert f.parent==p and sha(f.read_bytes())==h,n
v=data('validation.json');protocol=data('protocol.json');source=v['application_source'];assert source==m['application_source']==protocol['application_source']=='6a9e50b14fcffe078f38d75bd3813ed90d6a4b44'
assert sha((p/'protocol.json').read_bytes())==v['protocol_sha256'] and protocol['protocol_written_before_execution'] and v['exit_code']==0
assert v['counts']==dict(tests=2,passed=2,failures=0,errors=0,skipped=0) and sha((p/'verified.xml').read_bytes())==v['sanitized_report_sha256']
root=E.fromstring((p/'verified.xml').read_bytes())
for k in ['tests','failures','errors','skipped']:assert sum(int(x.get(k,0)) for x in root.iter('testsuite'))==v['counts'][k]
facts=[json.loads(n.get('value')) for n in root.iter('property') if n.get('name','').startswith('approved_purchase_burst.')];assert facts==v['cases'] and [[f['actions'],f['worker_threads']] for f in facts]==protocol['expected_cases']==[[8,2],[16,4]]
for f in facts:
 n=f['actions'];w=f['worker_threads'];assert f['independent_approvals']==f['initial_queue']==n and f['initial_receiver_rows']==0
 assert f['final']==dict(verified=n,actual_receiver_operations=n,actual_receiver_purchase_rows=n,claim_attempts_per_action=1,exact_stored_arguments_receipts_and_audit_verified=True,unexpected_action_failures=0)
 assert f['before_reconciliation']==dict(verified=n-1,outcome_unknown=1,actual_receiver_purchase_rows=n) and f['transport_counts']==dict(POST=n,GET=1)
 assert len(f['per_worker_claim_counts'])==w and {c['worker'] for c in f['per_worker_claim_counts']}==set(range(w)) and sum(c['claims_completed'] for c in f['per_worker_claim_counts'])==n
 calls=f['gateway_requests'];assert len(calls)==n+1 and Counter(c['method'] for c in calls)==dict(POST=n,GET=1)
 assert Counter(c['case_index'] for c in calls if c['method']=='POST')=={i:1 for i in range(n)}
 assert [c['case_index'] for c in calls if c['method']=='GET']==[0] and calls[-1]['method']=='GET'
 assert all(c['status']==(201 if c['method']=='POST' else 200) and c['gateway_request_ms']>=0 for c in calls)
 signals=f['operator_signals'];assert signals['before']==dict(actions=dict(queued=n),pending_unexpired_approvals=0)
 assert signals['uncertain']==dict(actions=dict(verified=n-1,outcome_unknown=1),recent_execution_failures=0)
 assert signals['after']==dict(actions=dict(verified=n),expired_executing_claims=0,recent_execution_failures=0)
 measure=f['measurement'];assert measure['approved_queue_worker_phase_seconds']>0 and measure['unknown_reconciliation_api_ms']>=0
 for field in ['submit_api_ms','decision_api_ms']:
  summary=measure[field];assert summary['samples']==n and 0<=summary['min']<=summary['mean']<=summary['max']==summary['p95_nearest_rank']
 assert abs(n/measure['approved_queue_worker_phase_seconds']-measure['actions_consumed_per_worker_phase_second'])<.002
assert sha((p/'probe.py').read_bytes())==protocol['probe_sha256'] and (p/'probe.py').read_bytes()==git(sec,'show',protocol['prior_probe_security_revision']+':'+protocol['prior_probe_folder']+'probe.py')
assert v['source_tree']==protocol['source_tree']==git(app,'rev-parse',source+'^{tree}').decode().strip()
assert v['dependencies_sha256']==protocol['dependencies_sha256']
for n,h in v['dependencies_sha256'].items():assert sha(git(app,'show',source+':'+n))==h,n
assert v['runtime_subtrees']==protocol['runtime_subtrees']
for n,h in v['runtime_subtrees'].items():assert git(app,'rev-parse','HEAD:'+n).decode().strip()==h==git(app,'rev-parse',source+':'+n).decode().strip(),n
assert data('cleanup.json')['owned_fixture_tree_removed']
assert m['production_acceptance'] is v['production_acceptance'] is False and m['risk_acceptance'] is None and m['image_adoption']=={'default':'HOLD','experimental':'HOLD'} and v['independent_review']=='PENDING'
print(json.dumps(dict(audit='PASSED',application_source=source,packet_hashes=8,counts=v['counts'],dependencies_verified=len(v['dependencies_sha256']),synthetic_purchases=24,batches=[[f['actions'],f['worker_threads']] for f in facts],scope='Offline consistency only. Stored effect assertions and cleanup/order are runner observations,not independently timestamped/proven by hashes. No new purchases,capacity acceptance or production acceptance.')))
