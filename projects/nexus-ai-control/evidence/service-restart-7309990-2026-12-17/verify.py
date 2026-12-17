"""Offline source/report consistency only; no process execution or release acceptance."""
from pathlib import Path
import argparse,hashlib,json,subprocess,sys,xml.etree.ElementTree as E
if sys.flags.optimize:raise SystemExit("Run without -O")
q=argparse.ArgumentParser();q.add_argument('packet');q.add_argument('--application',required=True);q.add_argument('--security',required=True);args=q.parse_args();p=Path(args.packet).resolve();app=Path(args.application).resolve();sec=Path(args.security).resolve();sha=lambda b:hashlib.sha256(b).hexdigest()
def git(d,*a):return subprocess.check_output(['git','-c','safe.directory='+d.as_posix(),'-c','core.longpaths=true',*a],cwd=d)
def data(n):return json.loads((p/n).read_bytes())
m=data('manifest.json');assert len(m['files_sha256'])==10
for n,h in m['files_sha256'].items():
 f=(p/n).resolve();assert f.parent==p and sha(f.read_bytes())==h,n
v=data('validation.json');protocol=data('protocol.json');source=v['application_source'];assert source==m['application_source']==protocol['application_source']=='7309990cb39bea01586ea3fa5651871504814d56'
assert sha((p/'protocol.json').read_bytes())==v['protocol_sha256'] and protocol['protocol_written_before_execution'] and v['exit_code']==0
assert v['counts']==dict(tests=2,passed=2,failures=0,errors=0,skipped=0) and sha((p/'verified.xml').read_bytes())==v['sanitized_report_sha256']
root=E.fromstring((p/'verified.xml').read_bytes())
for k in ['tests','failures','errors','skipped']:assert sum(int(x.get(k,0)) for x in root.iter('testsuite'))==v['counts'][k]
facts=[json.loads(n.get('value')) for n in root.iter('property') if n.get('name','').startswith('service_restart.')];assert facts==v['cases'];by={f['checkpoint']:f for f in facts};assert set(by)==set(protocol['expected_cases'])=={'verified_purchase','pending_approval'}
for f in facts:
 assert f['schema']==12 and f['final_status']=='verified' and f['final_attempts']==f['final_mock_calls']==1
 assert all(f[k] for k in ['original_action_approval_ids_and_hash_retained','original_audit_ids_preserved','independent_approver_verified','self_approval_denied_before_dispatch'])
 for event in ['approval.approved','execution.started','execution.verified']:assert f['purchase_audit_events'].count(event)==1
 assert len(f['cycles'])==2 and [c['number'] for c in f['cycles']]==[1,2]
 for c in f['cycles']:
  assert len(c['owned'])==4 and c['survivors']==[] and c['port_closed'] and c['exit_code']==130
  assert all(x['pid']>0 and x['created']>0 for x in c['owned'])
  assert c['startup_observation_seconds']>=0 and c['stop_observation_seconds']>=0
 assert {(x['pid'],x['created']) for x in f['cycles'][0]['owned']}.isdisjoint({(x['pid'],x['created']) for x in f['cycles'][1]['owned']})
assert by['verified_purchase']['state_before_stop']=='verified' and by['verified_purchase']['attempts_before_stop']==by['verified_purchase']['mock_calls_before_stop']==1 and by['verified_purchase']['verified_result_unchanged'] and by['verified_purchase']['completed_action_not_redispatched']
assert by['pending_approval']['state_before_stop']=='awaiting_approval' and by['pending_approval']['attempts_before_stop']==by['pending_approval']['mock_calls_before_stop']==0
assert sha((p/'probe.py').read_bytes())==protocol['probe_sha256'] and (p/'probe.py').read_bytes()==git(sec,'show',protocol['prior_probe_security_revision']+':'+protocol['prior_probe_folder']+'probe.py')
assert v['source_tree']==protocol['source_tree']==git(app,'rev-parse',source+'^{tree}').decode().strip()
assert v['dependencies_sha256']==protocol['dependencies_sha256']
for n,h in v['dependencies_sha256'].items():assert sha(git(app,'show',source+':'+n))==h,n
assert v['runtime_subtrees']==protocol['runtime_subtrees']
for n,h in v['runtime_subtrees'].items():assert git(app,'rev-parse','HEAD:'+n).decode().strip()==h==git(app,'rev-parse',source+':'+n).decode().strip(),n
assert data('cleanup.json')['owned_fixture_tree_removed'] and data('cleanup.json')['retained_survivors']==0
assert m['production_acceptance'] is v['production_acceptance'] is False and m['risk_acceptance'] is None and m['image_adoption']=={'default':'HOLD','experimental':'HOLD'} and v['independent_review']=='PENDING'
print(json.dumps(dict(audit='PASSED',application_source=source,packet_hashes=10,counts=v['counts'],dependencies_verified=len(v['dependencies_sha256']),owned_console_lifetimes=4,held_per_lifetime=4,retained_survivors=0,scope='Offline consistency only. Process teardown and protocol ordering are retained runner observations,not independently timestamped/proven by hashes. No process execution,production acceptance or independent attestation.')))
