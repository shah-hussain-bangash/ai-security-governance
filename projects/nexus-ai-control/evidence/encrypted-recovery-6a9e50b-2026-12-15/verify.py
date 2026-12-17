"""Offline packet/source consistency, not a recovery execution or independent acceptance."""
from pathlib import Path
import argparse,hashlib,json,subprocess,xml.etree.ElementTree as E
q=argparse.ArgumentParser();q.add_argument('packet');q.add_argument('--application',required=True);q.add_argument('--security',required=True);args=q.parse_args();p=Path(args.packet).resolve();app=Path(args.application).resolve();sec=Path(args.security).resolve();sha=lambda b:hashlib.sha256(b).hexdigest()
def git(d,*a):return subprocess.check_output(['git','-c','safe.directory='+d.as_posix(),'-c','core.longpaths=true',*a],cwd=d)
def data(n):return json.loads((p/n).read_bytes())
m=data('manifest.json');assert len(m['files_sha256'])==8
for n,h in m['files_sha256'].items():
 f=(p/n).resolve();assert f.parent==p and sha(f.read_bytes())==h,n
v=data('validation.json');protocol=data('protocol.json');source=v['application_source'];assert source==m['application_source']==protocol['application_source']=='6a9e50b14fcffe078f38d75bd3813ed90d6a4b44'
assert sha((p/'protocol.json').read_bytes())==v['protocol_sha256'] and protocol['protocol_written_before_execution'] and v['exit_code']==0
assert v['counts']==dict(tests=3,passed=3,failures=0,errors=0,skipped=0) and sha((p/'verified.xml').read_bytes())==v['sanitized_report_sha256']
root=E.fromstring((p/'verified.xml').read_bytes())
for k in ['tests','failures','errors','skipped']:assert sum(int(x.get(k,0)) for x in root.iter('testsuite'))==v['counts'][k]
facts=[json.loads(n.get('value')) for n in root.iter('property') if n.get('name','').startswith('procurement.encrypted_recovery.')];assert facts==v['cases'];by={f['checkpoint']:f for f in facts};assert set(by)==set(protocol['expected_cases'])=={'approved_queue','revoked_reviewer','committed_unknown'}
for f in facts:
 assert f['schema']==12 and f['worker_claim_attempts']==1
 assert all(f[k] for k in ['independent_reviewer','wrong_key_no_destination','existing_destination_rejected','source_rows_unchanged','all_snapshot_rows_equal_before_activation','original_action_audit_ids_preserved','receiver_outside_snapshot'])
 assert f['receiver_purchase_rows']==f['receiver_operation_count']==(0 if f['checkpoint']=='revoked_reviewer' else 1)
 assert f['transport_methods']==f['source_transport_methods']+f['restored_transport_methods']
 if f['checkpoint']=='revoked_reviewer':assert f['final_status']=='blocked' and f['transport_methods']==[] and f['audit_events'].count('execution.blocked')==1 and 'execution.started' not in f['audit_events']
 else:
  assert f['final_status']=='verified' and f['receiver_exact_arguments_and_receipt_verified'] and f['transport_methods']==['POST','GET']
  for event in ['execution.started','execution.outcome_unknown','execution.reconciled']:assert f['audit_events'].count(event)==1
 assert f['encrypted_archive_bytes']>0 and all(isinstance(t,(int,float)) and t>=0 for t in f['timings_ms'].values())
assert by['approved_queue']['source_transport_methods']==[] and by['approved_queue']['restored_transport_methods']==['POST','GET']
assert by['committed_unknown']['source_transport_methods']==['POST'] and by['committed_unknown']['restored_transport_methods']==['GET'] and by['committed_unknown']['preexisting_committed_receiver_rows_unchanged']
assert sha((p/'probe.py').read_bytes())==protocol['probe_sha256'] and (p/'probe.py').read_bytes()==git(sec,'show',protocol['prior_probe_security_revision']+':'+protocol['prior_probe_folder']+'probe.py')
assert v['source_tree']==protocol['source_tree']==git(app,'rev-parse',source+'^{tree}').decode().strip()
assert v['dependencies_sha256']==protocol['dependencies_sha256']
for n,h in v['dependencies_sha256'].items():assert sha(git(app,'show',source+':'+n))==h,n
assert v['runtime_subtrees']==protocol['runtime_subtrees']
for n,h in v['runtime_subtrees'].items():assert git(app,'rev-parse','HEAD:'+n).decode().strip()==h==git(app,'rev-parse',source+':'+n).decode().strip(),n
cleanup=data('cleanup.json');assert cleanup['owned_fixture_tree_removed'] and cleanup['encrypted_archives_plaintext_copies_databases_removed']
assert m['production_acceptance'] is v['production_acceptance'] is False and m['risk_acceptance'] is None and m['image_adoption']=={'default':'HOLD','experimental':'HOLD'} and v['independent_review']=='PENDING'
print(json.dumps(dict(audit='PASSED',application_source=source,packet_hashes=8,counts=v['counts'],dependencies_verified=len(v['dependencies_sha256']),receiver_rows={n:f['receiver_purchase_rows'] for n,f in by.items()},restored_methods={n:f['restored_transport_methods'] for n,f in by.items()},scope='Offline consistency only. Cleanup/pre-execution ordering are retained runner observations,not independently timestamped/proven by hashes. No fresh recovery run or production acceptance.')))
