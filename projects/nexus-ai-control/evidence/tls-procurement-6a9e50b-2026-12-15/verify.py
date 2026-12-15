"""Offline hashes/facts/source audit; this does not rerun a purchase or accept release risk."""
from pathlib import Path
import argparse,hashlib,json,subprocess,xml.etree.ElementTree as E
q=argparse.ArgumentParser();q.add_argument('packet');q.add_argument('--application',required=True);q.add_argument('--security',required=True);args=q.parse_args()
p=Path(args.packet).resolve();app=Path(args.application).resolve();sec=Path(args.security).resolve()
sha=lambda b:hashlib.sha256(b).hexdigest()
def git(d,*a):return subprocess.check_output(['git','-c','safe.directory='+d.as_posix(),'-c','core.longpaths=true',*a],cwd=d)
def data(n):return json.loads((p/n).read_bytes())
m=data('manifest.json');assert len(m['files_sha256'])==9
for n,h in m['files_sha256'].items():
 f=(p/n).resolve();assert f.parent==p and sha(f.read_bytes())==h,n
v=data('validation.json');protocol=data('protocol.json');source=v['application_source']
assert source==m['application_source']==protocol['application_source']=='6a9e50b14fcffe078f38d75bd3813ed90d6a4b44'
assert sha((p/'protocol.json').read_bytes())==v['protocol_sha256'] and protocol['protocol_written_before_execution']
assert v['exit_code']==0 and v['counts']==dict(tests=8,passed=8,failures=0,errors=0,skipped=0)
assert sha((p/'verified.xml').read_bytes())==v['sanitized_junit_sha256']
root=E.fromstring((p/'verified.xml').read_bytes())
for k in ['tests','failures','errors','skipped']:assert sum(int(s.get(k,0)) for s in root.iter('testsuite'))==v['counts'][k]
facts={x.get('name'):json.loads(x.get('value')) for x in root.iter('property') if x.get('name','').startswith('tls_procurement.')}
assert facts==v['tls_cases'];g=facts['tls_procurement.governed'];c=facts['tls_procurement.receiver_contract']
assert g['receiver_http_methods']==['POST','GET'] and g['denied_reconcile']==[dict(status=403,code='FORBIDDEN')]*2
assert g['reconcile_status']==200 and g['repeated_verified_reconcile_status']==409 and g['execution_attempts']==g['receiver_result_rows']==g['receiver_call_rows']==1
assert all(g[k] for k in ['policy_denied_before_network','authenticated_independent_review','untrusted_ca_rejected_before_http','duplicate_admission_same_action','stored_receiver_bytes_unchanged','original_audit_ids_preserved','request_fingerprint_unchanged','exact_arguments_and_original_receipt_verified'])
assert g['self_approval_status']==403 and g['wrong_fingerprint_status']==409
for event in ['approval.approved','execution.started','execution.outcome_unknown','execution.reconciled']:assert g['action_audit_events'].count(event)==1
assert g['action_audit_events'].count('execution.verified')==0
assert c['receiver_http_methods']==['POST','POST','POST','GET'] and c['duplicate_status']==200 and c['conflicting_key_status']==409 and c['authoritative_lookup_status']==200 and c['receiver_result_rows']==c['receiver_call_rows']==1
assert c['stored_receiver_bytes_unchanged'] and c['exact_arguments_and_original_receipt_verified']
cases=[x.get('name') for x in root.iter('testcase') if 'test_expired_worker_cannot_overwrite_reconciliation_or_resolve_unknown' in x.get('name','')]
assert len(cases)==len(v['stale_claim_cases'])==6
assert all(sum(late in n for n in cases)==2 for late in ['success','timeout','rejection']) and sum('True' in n for n in cases)==sum('False' in n for n in cases)==3
assert sha((p/'probe.py').read_bytes())==protocol['probe_sha256'] and sha((p/'stale-claim-test.py').read_bytes())==protocol['stale_claim_sha256']
old=protocol['prior_probe_security_revision']+':'+protocol['prior_probe_folder']
for n in ['probe.py','stale-claim-test.py']:assert (p/n).read_bytes()==git(sec,'show',old+n)
assert (p/'stale-claim-test.py').read_bytes()==git(app,'show',source+':backend/tests/test_execution_completion_fence.py')
assert v['source_tree']==protocol['source_tree']==git(app,'rev-parse',source+'^{tree}').decode().strip()
assert protocol['source_dependencies_sha256']==v['source_dependencies_sha256']
for n,h in v['source_dependencies_sha256'].items():assert sha(git(app,'show',source+':'+n))==h,n
assert protocol['runtime_subtrees']==v['runtime_subtrees']
for n,h in v['runtime_subtrees'].items():assert git(app,'rev-parse','HEAD:'+n).decode().strip()==h==git(app,'rev-parse',source+':'+n).decode().strip(),n
assert data('cleanup.json')['owned_fixture_tree_removed']
assert m['production_acceptance'] is False and m['image_adoption']=={'default':'HOLD','experimental':'HOLD'} and m['risk_acceptance'] is None
print(json.dumps(dict(audit='PASSED',application_source=source,packet_hashes=9,tests=v['counts'],governed_receiver_methods=g['receiver_http_methods'],separate_contract_methods=c['receiver_http_methods'],stale_claim_cases=6,source_bindings_verified=len(v['source_dependencies_sha256']),scope='Offline consistency audit; no new runtime test,independent attestation,security acceptance or production acceptance. Cleanup is a retained runner observation,not independently proven by hashes.')))
