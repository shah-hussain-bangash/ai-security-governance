from pathlib import Path
import argparse,hashlib,json,subprocess,xml.etree.ElementTree as E
p=argparse.ArgumentParser();p.add_argument('--packet',type=Path,default=Path(__file__).resolve().parent);p.add_argument('--application',type=Path);args=p.parse_args();root=args.packet.resolve();sha=lambda b:hashlib.sha256(b).hexdigest();data=lambda n:json.loads((root/n).read_bytes());m=data('manifest.json');assert m['application_source']=='803f7fdd43eeca3b5c345f15d3b7f9fc6a8750be'
files={p.relative_to(root).as_posix() for p in root.rglob('*') if p.is_file() and p.name!='manifest.json'};assert files==set(m['files_sha256'])
for n,h in m['files_sha256'].items():
 q=(root/n).resolve();assert q.is_relative_to(root) and not q.is_symlink() and sha(q.read_bytes())==h
v=data('validation.json');assert v['counts']==dict(tests=1,passed=1,failures=0,errors=0,skipped=0);assert v['warnings']['count']==1 and v['new_product_changes']==v['new_ci_image_scan_model_runs']==0
facts=[json.loads(x.get('value')) for x in E.parse(root/'results.xml').iter('property') if x.get('name')=='unknown_restart.committed_unknown'];assert len(facts)==1;f=facts[0];assert f==v['case'];assert f['state_before_stop']==f['state_after_restart_before_lookup']=='outcome_unknown' and f['final_status']=='verified' and f['purchase_attempts_before_after']==[1,1]
assert f['stored_result_rows']==f['stored_call_rows']==f['new_reconciliation_audit_entries']==1 and f['original_audit_ids_preserved'] and f['stored_business_rows_byte_for_row_unchanged'] and f['exact_original_receipt_and_arguments_verified'] and not f['external_write_automatically_repeated']
assert f['self_approval_status']==f['missing_csrf_reconcile_status']==f['reviewer_without_operate_reconcile_status']==403 and f['reconcile_status']==200 and f['repeated_reconcile_status']==409 and f['repeated_reconcile_code']=='NOT_UNKNOWN'
assert len(f['cycles'])==2 and all(x['exit_code']==130 and x['port_closed'] and not x['survivors'] for x in f['cycles']);assert {(x['pid'],x['created']) for x in f['cycles'][0]['owned']}.isdisjoint({(x['pid'],x['created']) for x in f['cycles'][1]['owned']})
s=data('stored-state.json');a=s['action'];approval=s['approval'];assert a['status']=='verified' and a['attempts']==1 and approval['status']=='approved' and approval['approver_id']!=a['requester_id'] and approval['payload_hash']==a['payload_hash'];assert sha(json.dumps(a['envelope'],sort_keys=True,separators=(',',':'),ensure_ascii=True).encode())==a['payload_hash']
assert len(s['business_results'])==len(s['business_calls'])==1;receipt=json.loads(s['business_results'][0]['payload']);assert receipt['state']=='created' and a['verification']==dict(matched=True,result=receipt,reconciled=True) and all(receipt[k]==val for k,val in a['envelope']['arguments'].items())
events=[x['event'] for x in s['audit_events']];assert sorted(events)==sorted(f['purchase_audit_events']) and len(events)==6 and events.count('execution.reconciled')==events.count('execution.started')==1 and 'execution.verified' not in events
protocol=data('protocol.json');assert protocol['protocol_written_before_execution'] and sha((root/'test_unknown_restart.py').read_bytes())==protocol['probe_sha256'];assert data('cleanup.json')['owned_fixture_root_removed']
if args.application:
 app=args.application.resolve();git=lambda *a:subprocess.check_output(['git','-c','safe.directory='+app.as_posix(),'-c','core.longpaths=true',*a],cwd=app)
 for n,h in protocol['source_files_sha256_lf'].items():assert sha(git('show',m['application_source']+':'+n).replace(b'\r\n',b'\n'))==h
 for n in ['backend','frontend','scripts','.github/workflows','infra']:assert git('rev-parse','HEAD:'+n)==git('rev-parse',m['application_source']+':'+n)
print(json.dumps(dict(application_source=m['application_source'],verified_files=len(files),passed=1,failures_errors_skips=0,warning_count=1,owned_launcher_lifetimes=2,stored_purchase_effects=1,purchase_attempts=1,production_acceptance=False)))
