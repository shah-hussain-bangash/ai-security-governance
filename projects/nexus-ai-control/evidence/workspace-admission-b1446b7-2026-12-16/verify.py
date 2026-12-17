"""Offline source/report consistency only; no Docker,application,database or network execution."""
from pathlib import Path
import argparse,hashlib,json,subprocess,xml.etree.ElementTree as E
def main():
 p=argparse.ArgumentParser();p.add_argument('--security',required=True,type=Path);p.add_argument('--application',required=True,type=Path);a=p.parse_args();sec=a.security.resolve();app=a.application.resolve();folder='projects/nexus-ai-control/evidence/workspace-admission-b1446b7-2026-12-16';root=sec/folder;sha=lambda b:hashlib.sha256(b).hexdigest();read=lambda n:json.loads((root/n).read_bytes());git=lambda repo,*args:subprocess.check_output(['git','-c','safe.directory='+repo.as_posix(),'-c','core.longpaths=true',*args],cwd=repo)
 manifest=read('manifest.json');source=manifest['application_source'];assert source=='b1446b761433e6b5e4e0bcd75f51127e37aa7c4b';assert {p.relative_to(root).as_posix() for p in root.rglob('*') if p.is_file() and p.name!='manifest.json'}==set(manifest['files_sha256']);assert (root/'manifest.json').read_bytes()==git(sec,'show','HEAD:'+folder+'/manifest.json')
 for n,h in manifest['files_sha256'].items():
  path=root/n;assert path.resolve().is_relative_to(root) and not path.is_symlink();assert sha(path.read_bytes())==h==sha(git(sec,'show','HEAD:'+folder+'/'+n))
 binding=read('source-binding.json');f=read('frozen-protocol/freeze-manifest.json');frozen=binding['protocol_freeze_commit'];assert frozen==manifest['protocol_freeze_commit']
 for n,h in f['files_sha256'].items():assert sha((root/'frozen-protocol'/n).read_bytes())==h==sha(git(app,'show',frozen+':'+binding['protocol_folder']+'/'+n))
 for n,h in binding['runtime_subtrees'].items():assert git(app,'rev-parse','HEAD:'+n).decode().strip()==h==git(app,'rev-parse',source+':'+n).decode().strip()
 for n,h in binding['root_input_sha256_lf'].items():assert sha(git(app,'show','HEAD:'+n).replace(b'\r\n',b'\n'))==h
 xml=E.parse(root/'results.xml');assert {k:sum(int(x.get(k,0)) for x in xml.iter('testsuite')) for k in ['tests','failures','errors','skipped']}==dict(tests=6,failures=0,errors=0,skipped=0)
 observed=read('observations.json');cases=[json.loads(x.get('value')) for x in xml.iter('property') if x.get('name','').startswith('workspace_admission.')];assert cases==observed['cases'] and len(cases)==6
 assert {(x['workspace_relation'],x['round_number']) for x in cases}=={(relation,i) for relation in ['same','different'] for i in [1,2,3]}
 for x in cases:
  assert x['database_backend']=='postgresql' and x['database_version']=='16.15' and x['final_action_status']=='verified' and x['revocation_status']==200 and x['independent_approval'] and x['self_approval_status']==403 and x['original_approval_version_and_fingerprint_preserved'] and x['exact_stored_receipt_matches']
  assert x['stored_mock_effect_rows']==x['stored_mock_call_rows']==x['execution_claims']==1 and x['dispatch_audit_events'].count('execution.started')==x['dispatch_audit_events'].count('execution.verified')==1
  if x['workspace_relation']=='same':assert not x['revocation_committed_while_dispatch_held'] and any(w['wait_event_type']=='Lock' and w['blocking_dispatch'] for w in x['postgres_wait_observations']) and x['sequence'].index('dispatch_commit')<x['sequence'].index('revocation_commit') and x['revocation_audit_workspace']=='northstar'
  else:assert x['revocation_committed_while_dispatch_held'] and x['sequence'].index('revocation_commit')<x['sequence'].index('dispatch_commit') and x['revocation_audit_workspace']=='other'
 cleanup=read('container-cleanup.json');assert cleanup['owned_container_removed'] and cleanup['owned_label_verified'] and cleanup['images_pulled']==0 and not cleanup['primary_services_changed'];assert read('run.json')['exit_code']==0 and read('protocol.json')['postgres_image_config_id']=='sha256:0cefaabd882e42bcb2a2f3dc56d3ce4770560ba62fd7f197f1a2e008fd5731ab'
 assert not observed['fairness_or_capacity_accepted'] and not observed['production_acceptance']
 print(json.dumps(dict(application_source=source,protocol_freeze_commit=frozen,payload_file_hashes=len(manifest['files_sha256']),runtime_subtrees=8,passed=6,failures=0,errors=0,skipped=0,same_workspace_lock_schedules=3,different_workspace_progress_schedules=3,owned_container_removed=True,images_pulled=0,capacity_or_fairness_accepted=False,production_acceptance=False,scope='Unsigned offline retained-source/hash/report consistency,not a new Docker/DB/API test,load/fairness/latency,customer or production acceptance.')))
if __name__=='__main__':main()
