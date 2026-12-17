"""Offline retained-source/hash/cryptographic checks; requires existing cryptography runtime."""
from pathlib import Path
import argparse,hashlib,json,subprocess,sys,xml.etree.ElementTree as E
sys.dont_write_bytecode=True

def main():
 p=argparse.ArgumentParser();p.add_argument('--security',type=Path,required=True);p.add_argument('--application',type=Path,required=True);a=p.parse_args();sec=a.security.resolve();app=a.application.resolve();folder='projects/nexus-ai-control/evidence/signed-procurement-b1446b7-2026-12-16';root=sec/folder;sha=lambda b:hashlib.sha256(b).hexdigest();read=lambda n:json.loads((root/n).read_bytes());git=lambda repo,*args:subprocess.check_output(['git','-c','safe.directory='+repo.as_posix(),'-c','core.longpaths=true',*args],cwd=repo)
 m=read('manifest.json');source=m['application_source'];assert source=='b1446b761433e6b5e4e0bcd75f51127e37aa7c4b'
 assert {p.relative_to(root).as_posix() for p in root.rglob('*') if p.is_file() and p.name!='manifest.json'}==set(m['files_sha256'])
 assert (root/'manifest.json').read_bytes()==git(sec,'show','HEAD:'+folder+'/manifest.json')
 for n,h in m['files_sha256'].items():
  path=root/n;assert not Path(n).is_absolute() and '..' not in Path(n).parts and path.resolve().is_relative_to(root) and not path.is_symlink();assert sha(path.read_bytes())==h==sha(git(sec,'show','HEAD:'+folder+'/'+n))
 b=read('source-binding.json');assert b['protocol_freeze_commit']==m['protocol_freeze_commit'];f=read('frozen-protocol/freeze-manifest.json')
 for n,h in f['files_sha256'].items():assert sha((root/'frozen-protocol'/n).read_bytes())==h==sha(git(app,'show',b['protocol_freeze_commit']+':'+b['protocol_folder']+'/'+n))
 for n,h in b['runtime_subtrees'].items():assert git(app,'rev-parse','HEAD:'+n).decode().strip()==h==git(app,'rev-parse',source+':'+n).decode().strip()
 for n,h in b['root_input_sha256_lf'].items():assert sha(git(app,'show','HEAD:'+n).replace(b'\r\n',b'\n'))==h
 xml=E.parse(root/'results.xml');assert {k:sum(int(x.get(k,0)) for x in xml.iter('testsuite')) for k in ['tests','failures','errors','skipped']}==dict(tests=1,failures=0,errors=0,skipped=0)
 cases=[json.loads(x.get('value')) for x in xml.iter('property') if x.get('name')=='signed_procurement'];assert len(cases)==1;case=cases[0];assert read('observations.json')['case']==case
 assert case['authenticated_independent_approval'] and case['self_approval_status']==403 and case['receiver_methods']==['POST','GET'] and case['stored_effects']==case['stored_calls']==case['execution_claims']==1 and case['final_status']=='verified'
 assert case['original_approval_fingerprint_audit_preserved'] and case['business_rows_byte_identical'] and case['snapshot_untruncated'] and case['snapshot_intent_replay_same_snapshot'] and case['fixture_anchor_generated_before_export']
 for n in ['production_key_trust_accepted','receipt_contents_signed','audit_completeness_or_immutability_accepted','production_acceptance']:assert case[n] is False
 record=read('public/selected-synthetic-records.json');aid=record['action_id'];assert aid==case['action_id'];stored=record['stored_receiver_rows'];assert len(stored['results'])==len(stored['calls'])==1 and stored['results'][0][0]==stored['calls'][0][1]==aid and json.loads(stored['results'][0][1])==record['receipt']
 sys.path.insert(0,str(app/'backend'));from nexus.audit_signature import verify,canonical
 original=(root/'public/signed-metadata.json').read_bytes();public=(root/'public/fixture-public-key.pem').read_bytes();wrong=(root/'public/wrong-fixture-public-key.pem').read_bytes();assert b'BEGIN PUBLIC KEY' in public and b'PRIVATE KEY' not in public+wrong
 authenticated=verify(original,public,'northstar','staging');assert authenticated['authenticated_signature'] and authenticated['key_id']==case['signature_key_id'] and authenticated['records']==case['metadata_records'] and not authenticated['truncated']
 envelope=json.loads(original);assert canonical(envelope)==original;records=envelope['payload']['records'];action_records=[e for e in records if e['action_id']==aid];assert len(action_records)==case['signed_action_records'] and sorted(action_records,key=lambda x:x['id'])==sorted(record['action_audit_records'],key=lambda x:x['id'])
 assert all(set(e)=={'id','event','actor','action_id','trace_id','created_at_us'} for e in records)
 assert record['request_fingerprint'] not in original.decode() and record['receipt']['external_ref'] not in original.decode()
 expected=[dict(name=n,exit_code=c) for n,c in [('valid',0),('tampered',1),('wrong_key',1),('wrong_scope',1)]];assert case['offline_cli_outcomes']==expected
 assert [dict(name=x['name'],exit_code=x['exit_code']) for x in record['cli_outcomes']]==expected
 for x in record['cli_outcomes']:assert x['result']['authenticated_signature'] is (x['name']=='valid')
 negatives=[((root/'public/tampered-metadata.json').read_bytes(),public,'northstar'),(original,wrong,'northstar'),(original,public,'other')]
 for raw,key,workspace in negatives:
  try:verify(raw,key,workspace,'staging')
  except ValueError:pass
  else:raise AssertionError('Invalid signature/trust/scope accepted')
 cleanup=read('fixture-cleanup.json');assert cleanup['exact_owned_fixture_removed'] and cleanup['resolved_task_root_bound'] and cleanup['reparse_points']==0 and not cleanup['primary_state_changed'] and not cleanup['private_keys_or_whole_databases_published']
 assert read('run.json')['exit_code']==0
 print(json.dumps(dict(application_source=source,protocol_freeze_commit=b['protocol_freeze_commit'],payload_hashes=len(m['files_sha256']),runtime_subtrees=8,passed=1,failures=0,errors=0,skipped=0,stored_effects=1,execution_claims=1,signed_action_metadata_records=len(action_records),fixture_signature_verified=True,negative_signature_key_scope_checks_rejected=3,receipt_contents_signed=False,production_key_trust_accepted=False,audit_completeness_or_immutability_accepted=False,production_acceptance=False,scope='Offline retained Git/hash/JUnit/selected-row and cryptographic checks against fixture trust anchor;not a new API/worker/TLS/SQL/CI/build/scan/model/browser run or organizational trust/independent attestation.')))

if __name__=='__main__':main()
