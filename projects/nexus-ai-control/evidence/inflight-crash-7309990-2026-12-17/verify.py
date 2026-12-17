from pathlib import Path
import argparse,hashlib,json,subprocess,sys,xml.etree.ElementTree as E
if sys.flags.optimize:raise SystemExit("Run without -O")
p=argparse.ArgumentParser();p.add_argument('--packet',type=Path,default=Path(__file__).resolve().parent);p.add_argument('--application',type=Path);args=p.parse_args();root=args.packet.resolve();sha=lambda b:hashlib.sha256(b).hexdigest();data=lambda n:json.loads((root/n).read_bytes());m=data('manifest.json');assert m['application_source']=='7309990cb39bea01586ea3fa5651871504814d56'
files={p.relative_to(root).as_posix() for p in root.rglob('*') if p.is_file() and p.name!='manifest.json'};assert files==set(m['files_sha256'])
for n,h in m['files_sha256'].items():
 q=(root/n).resolve();assert q.is_relative_to(root) and not q.is_symlink() and sha(q.read_bytes())==h
v=data('validation.json');assert v['counts']==dict(tests=1,passed=1,failures=0,errors=0,skipped=0) and v['new_product_changes']==v['new_ci_image_scan_model_runs']==0
facts=[json.loads(x.get('value')) for x in E.parse(root/'results.xml').iter('property') if x.get('name')=='inflight_crash.committed_receiver'];assert len(facts)==1;f=facts[0];assert f==v['case'];assert f['state_when_terminated']==f['state_before_lease_expiry']=='executing' and f['state_after_natural_lease_expiry']=='outcome_unknown' and f['final_status']=='verified' and f['execution_attempts']==1
assert f['first_worker_exit_code']==f['replacement_worker_exit_code']==1 and f['owned_processes_reaped'] and len(set(f['worker_pids']))==2 and f['receiver_effect_rows']==f['receiver_committed_call_rows']==1
assert f['source_worker_main_unmodified'] and not f['clock_database_lease_worker_auth_patched'] and f['tls_certificate_verification'] and f['private_ca_generated'];assert f['sequence']==['receiver_effect_committed','first_worker_terminated_before_response','receiver_hold_released','replacement_worker_recorded_natural_lease_expiry','owner_reconciled_original_receipt']
assert [x['status'] for x in f['natural_lease_observations']]==['executing','outcome_unknown'] and f['natural_lease_observations'][-1]['wall_epoch']>f['original_lease_epoch']
s=data('stored-state.json');a=s['action'];approval=s['approval'];assert a['status']=='verified' and a['attempts']==1 and a['lease_until']==f['original_lease_epoch'] and approval['status']=='approved' and approval['approver_id']!=a['requester_id'] and approval['payload_hash']==a['payload_hash'];assert sha(json.dumps(a['envelope'],sort_keys=True,separators=(',',':'),ensure_ascii=True).encode())==a['payload_hash']
assert len(s['receiver_results'])==len(s['receiver_committed_calls'])==1;receipt=json.loads(s['receiver_results'][0]['payload']);assert receipt['state']=='created' and a['verification']==dict(matched=True,result=receipt,reconciled=True) and all(receipt[k]==val for k,val in a['envelope']['arguments'].items())
tuples=dict(results=[[x['intent'],x['payload']] for x in s['receiver_results']],calls=[[x['id'],x['intent']] for x in s['receiver_committed_calls']]);assert sha(json.dumps(tuples,sort_keys=True,separators=(',',':')).encode())==s['receiver_rows_sha256']==f['receiver_rows_before_sha256']==f['receiver_rows_after_sha256']
assert f['receiver_http_requests']==[dict(method='POST',path='/api/v1/purchase-requests'),dict(method='GET',path='/api/v1/operations/'+a['id'])]
events=[x['event'] for x in s['audit_events']];assert sorted(events)==sorted(f['audit_events']) and len(events)==6
for name in ['execution.started','execution.lease_expired','execution.reconciled']:assert events.count(name)==1
assert not any(name in events for name in ['execution.outcome_unknown','execution.verified','execution.late_result_ignored']);assert f['self_approval_status']==f['reviewer_reconcile_status']==403 and f['owner_reconcile_status']==200 and f['repeated_verified_reconcile_status']==409
protocol=data('protocol.json');assert protocol['protocol_written_before_execution'] and protocol['worker_lease_source_seconds']==60 and sha((root/'test_inflight_crash.py').read_bytes())==protocol['probe_sha256'];assert data('cleanup.json')['owned_fixture_root_removed']
if args.application:
 app=args.application.resolve();git=lambda *a:subprocess.check_output(['git','-c','safe.directory='+app.as_posix(),'-c','core.longpaths=true',*a],cwd=app)
 for n,h in protocol['source_files_sha256_lf'].items():assert sha(git('show',m['application_source']+':'+n).replace(b'\r\n',b'\n'))==h
 for n in ['backend','frontend','scripts','.github/workflows','infra']:assert git('rev-parse','HEAD:'+n)==git('rev-parse',m['application_source']+':'+n)
 binding=data('source-binding.json')
 for n,h in binding['runtime_subtrees'].items():assert git('rev-parse','HEAD:'+n).decode().strip()==h
 for n,h in binding['files_sha256_lf'].items():assert sha(git('show','HEAD:'+n).replace(b'\r\n',b'\n'))==h
print(json.dumps(dict(application_source=m['application_source'],verified_files=len(files),passed=1,failures_errors_skips=0,receiver_posts=1,receiver_gets=1,stored_purchase_effects=1,execution_attempts=1,natural_lease_expiry=True,source_binding_checked=bool(args.application),production_acceptance=False)))
