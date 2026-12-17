"""Unsigned offline source/hash/report/selected-row consistency; no runtime execution."""
from pathlib import Path
import argparse,hashlib,json,subprocess,xml.etree.ElementTree as E

def main():
 p=argparse.ArgumentParser();p.add_argument('--security',type=Path,required=True);p.add_argument('--application',type=Path,required=True);a=p.parse_args();sec=a.security.resolve();app=a.application.resolve();folder='projects/nexus-ai-control/evidence/tls-negative-lookup-b1446b7-2026-12-16';root=sec/folder;sha=lambda b:hashlib.sha256(b).hexdigest();read=lambda n:json.loads((root/n).read_bytes());git=lambda repo,*args:subprocess.check_output(['git','-c','safe.directory='+repo.as_posix(),'-c','core.longpaths=true',*args],cwd=repo)
 m=read('manifest.json');source=m['application_source'];assert source=='b1446b761433e6b5e4e0bcd75f51127e37aa7c4b'
 assert {x.relative_to(root).as_posix() for x in root.rglob('*') if x.is_file() and x.name!='manifest.json'}==set(m['files_sha256'])
 assert (root/'manifest.json').read_bytes()==git(sec,'show','HEAD:'+folder+'/manifest.json')
 for n,h in m['files_sha256'].items():
  path=root/n;assert path.resolve().is_relative_to(root) and not path.is_symlink();assert sha(path.read_bytes())==h==sha(git(sec,'show','HEAD:'+folder+'/'+n))
 b=read('source-binding.json');assert b['protocol_freeze_commit']==m['protocol_freeze_commit'];f=read('frozen-protocol/freeze-manifest.json')
 for n,h in f['files_sha256'].items():assert sha((root/'frozen-protocol'/n).read_bytes())==h==sha(git(app,'show',b['protocol_freeze_commit']+':'+b['protocol_folder']+'/'+n))
 for n,h in b['runtime_subtrees'].items():assert git(app,'rev-parse','HEAD:'+n).decode().strip()==h==git(app,'rev-parse',source+':'+n).decode().strip()
 for n,h in b['root_input_sha256_lf'].items():assert sha(git(app,'show','HEAD:'+n).replace(b'\r\n',b'\n'))==h
 for n,h in read('protocol.json')['source_dependencies_sha256'].items():assert sha(git(app,'show',source+':'+n))==h
 xml=E.parse(root/'results.xml');assert {k:sum(int(x.get(k,0)) for x in xml.iter('testsuite')) for k in ['tests','failures','errors','skipped']}==dict(tests=4,failures=0,errors=0,skipped=0)
 cases=[json.loads(x.get('value')) for x in xml.iter('property') if x.get('name','').startswith('tls_negative_lookup.')];observed=read('observations.json');assert cases==observed['cases']
 assert {c['mode'] for c in cases}=={'missing','mismatched_receipt','unavailable','wrong_tenant'}
 rows=read('stored-effects-and-audit.json');assert rows['read_only_export'] and len(rows['cases'])==4
 for c in cases:
  unmatched=c['mode'] in ('missing','mismatched_receipt');assert c['first_reconcile_status']==(200 if unmatched else 503) and c['intermediate_status']=='outcome_unknown'
  assert c['first_matched'] is (False if unmatched else None) and c['first_error_code']==(None if unmatched else 'RECONCILIATION_UNAVAILABLE')
  assert c['receiver_http_methods']==['POST','GET','GET'] and c['receiver_post_count']==1 and c['receiver_get_count']==2
  assert c['receiver_get_http_statuses']==[404 if c['mode']=='missing' else 503 if c['mode']=='unavailable' else 200,200]
  assert c['stored_result_rows']==c['stored_call_rows']==c['execution_claims']==1 and c['empty_worker_polls']==9
  assert c['authenticated_independent_approval'] and c['self_approval_status']==403 and c['original_approval_and_fingerprint_preserved'] and c['original_audit_ids_preserved']
  assert c['final_status']=='verified' and c['final_reconcile_status']==200 and c['final_original_receipt_matches'] and c['repeated_verified_reconcile_status']==409
  assert c['intermediate_reconciliation_audit_count']==int(unmatched) and c['reconciled_audit_statuses']==(['outcome_unknown','verified'] if unmatched else ['verified'])
  row=next(x for x in rows['cases'] if x['mode']==c['mode']);action=row['action'];approval=row['approval'];results=row['receiver_results'];calls=row['receiver_calls'];audits=row['audit_records']
  assert len(results)==len(calls)==1 and results[0]['intent']==calls[0]['intent']==approval['action_id']==action['id']
  stored=dict(results=[[x['intent'],x['payload']] for x in results],calls=[[x['id'],x['intent']] for x in calls]);assert sha(json.dumps(stored,sort_keys=True).encode())==c['stored_receiver_sha256_before']==c['stored_receiver_sha256_after']
  receipt=json.loads(results[0]['payload']);assert action['verification']==dict(matched=True,result=receipt,reconciled=True) and all(receipt[k]==v for k,v in action['envelope']['arguments'].items())
  assert action['status']=='verified' and action['attempts']==1 and approval['status']=='approved' and approval['approver_id']!=action['requester_id']
  assert action['payload_hash']==approval['payload_hash'] and action['policy_version']==approval['policy_version']
  assert len({e['id'] for e in audits})==len(audits) and sorted(e['event'] for e in audits)==sorted(c['action_audit_events'])
  assert [e['detail']['status'] for e in audits if e['event']=='execution.reconciled']==c['reconciled_audit_statuses']
  for n in ['approval.approved','execution.started','execution.outcome_unknown']:assert c['action_audit_events'].count(n)==1
  assert c['action_audit_events'].count('execution.verified')==0
 cleanup=read('fixture-cleanup.json');assert cleanup['exact_owned_fixture_removed'] and cleanup['resolved_task_root_bound'] and cleanup['reparse_points']==0 and not cleanup['primary_state_changed'] and not cleanup['whole_databases_or_private_keys_published']
 assert read('run.json')['exit_code']==0 and not observed['production_acceptance'] and not observed['universal_exactly_once_accepted']
 print(json.dumps(dict(application_source=source,protocol_freeze_commit=b['protocol_freeze_commit'],payload_hashes=len(m['files_sha256']),runtime_subtrees=8,passed=4,failures=0,errors=0,skipped=0,selected_actual_synthetic_effects=4,selected_actual_audits=sum(len(c['audit_records']) for c in rows['cases']),receiver_posts_per_case=1,receiver_gets_per_case=2,universal_exactly_once_accepted=False,production_acceptance=False,scope='Unsigned offline retained Git/hash/report/selected-row consistency only;no new app/receiver/TLS/database/model/CI/build/scan or independent attestation.')))

if __name__=='__main__':main()
