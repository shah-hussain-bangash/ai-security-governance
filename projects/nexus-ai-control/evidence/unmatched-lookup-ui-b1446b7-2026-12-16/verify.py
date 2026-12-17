"""Unsigned offline source/hash/report/selected-row checks; no browser or runtime calls."""
from pathlib import Path
import argparse,ast,hashlib,json,struct,subprocess,xml.etree.ElementTree as E

def main():
 p=argparse.ArgumentParser();p.add_argument('--security',type=Path,required=True);p.add_argument('--application',type=Path,required=True);a=p.parse_args();sec=a.security.resolve();app=a.application.resolve();folder='projects/nexus-ai-control/evidence/unmatched-lookup-ui-b1446b7-2026-12-16';root=sec/folder;read=lambda n:json.loads((root/n).read_bytes());sha=lambda b:hashlib.sha256(b).hexdigest();git=lambda repo,*args:subprocess.check_output(['git','-c','safe.directory='+repo.as_posix(),'-c','core.longpaths=true',*args],cwd=repo)
 m=read('manifest.json');source=m['application_source'];assert source=='b1446b761433e6b5e4e0bcd75f51127e37aa7c4b'
 assert {p.relative_to(root).as_posix() for p in root.rglob('*') if p.is_file() and p.name!='manifest.json'}==set(m['files_sha256'])
 assert (root/'manifest.json').read_bytes()==git(sec,'show','HEAD:'+folder+'/manifest.json')
 for n,h in m['files_sha256'].items():
  path=root/n;assert not Path(n).is_absolute() and '..' not in Path(n).parts and path.resolve().is_relative_to(root) and not path.is_symlink();assert sha(path.read_bytes())==h==sha(git(sec,'show','HEAD:'+folder+'/'+n))
 binding=read('source-binding.json');assert binding['protocol_freeze_commit']==m['protocol_freeze_commit'];frozen=read('frozen-protocol/freeze-manifest.json')
 for n,h in frozen['files_sha256'].items():assert sha((root/'frozen-protocol'/n).read_bytes())==h==sha(git(app,'show',m['protocol_freeze_commit']+':'+binding['protocol_folder']+'/'+n))
 for n,h in binding['runtime_subtrees'].items():assert git(app,'rev-parse','HEAD:'+n).decode().strip()==h==git(app,'rev-parse',source+':'+n).decode().strip()
 for n,h in binding['root_input_sha256_lf'].items():assert sha(git(app,'show','HEAD:'+n).replace(b'\r\n',b'\n'))==h
 assets=read('protocol.json')['production_assets_sha256'];assert len(assets)==14 and assets==binding['assessed_production_assets_sha256']
 reference=binding['assessed_assets_reference'];assert json.loads(git(sec,'show',reference['commit']+':'+reference['path']))['production_assets_sha256']==assets
 xml=E.parse(root/'results.xml');assert {k:sum(int(x.get(k,0)) for x in xml.iter('testsuite')) for k in ['tests','failures','errors','skipped']}==dict(tests=4,failures=0,errors=0,skipped=0)
 cases=[json.loads(x.get('value')) for x in xml.iter('property') if x.get('name','').startswith('unmatched_operator.')];observed=read('observations.json');assert cases==observed['cases'] and observed['warnings']==[]
 assert {(c['width'],c['theme']) for c in cases}=={(w,t) for w in [320,1440] for t in ['light','dark']}
 rows=read('stored-effects-and-audit.json');assert rows['read_only_export'] and len(rows['cases'])==4
 for c in cases:
  assert c['initial_status']==c['intermediate_status']=='outcome_unknown' and c['first_reconcile_status']==200 and c['first_matched'] is False
  assert c['intermediate_reconciled_audit_status']=='outcome_unknown' and c['intermediate_uncertain_events']==2 and c['intermediate_verified_events']==0
  for name in ['intermediate_reconcile_enabled','intermediate_toast_and_unknown_row_visible','independent_exact_request_approval','requester_self_decision_disabled','approver_auditor_reconcile_disabled_and_skipped_by_tab','escape_returns_focus','automatic_reconcile_close_returns_focus','original_fingerprint_and_audit_ids_preserved','business_rows_byte_identical']:assert c[name]
  assert c['final_status']=='verified' and c['attempts']==c['stored_result_rows']==c['stored_call_rows']==1 and c['page_errors']==[]
  row=next(x for x in rows['cases'] if (x['width'],x['theme'])==(c['width'],c['theme']));action=row['action'];approval=row['approval'];results=row['receiver_results'];calls=row['receiver_calls'];audits=row['audit_records'];aid=action['id']
  assert c['lookup_intents']==[aid,aid] and len(results)==len(calls)==1 and results[0]['intent']==calls[0]['intent']==approval['action_id']==aid
  assert action['status']=='verified' and action['attempts']==1 and approval['status']=='approved' and approval['approver_id']!=action['requester_id']
  assert action['payload_hash']==approval['payload_hash'] and action['policy_version']==approval['policy_version']
  receipt=json.loads(results[0]['payload']);assert action['verification']==dict(matched=True,result=receipt,reconciled=True) and all(receipt[k]==v for k,v in action['envelope']['arguments'].items())
  assert sorted(e['event'] for e in audits)==sorted(c['audit_events']) and [e['detail']['status'] for e in audits if e['event']=='execution.reconciled']==['outcome_unknown','verified']
  assert c['audit_events'].count('execution.reconciled')==2 and 'execution.verified' not in c['audit_events']
 review=read('capture-review.json');assert review['raw_original_pngs'] and review['inspected_all_12'] and len(review['captures_sha256'])==12
 for n,h in review['captures_sha256'].items():
  raw=(root/'captures'/n).read_bytes();assert sha(raw)==h and raw[:8]==b'\x89PNG\r\n\x1a\n';width=320 if '-320-' in n else 1440;assert struct.unpack('>II',raw[16:24])==(width,1000)
 # Guarded test has no direct mouse/focus/form helper calls; read-only DOM focus observations are allowed.
 forbidden={'focus','click','dblclick','fill','select_option','scroll_into_view_if_needed','dispatch_event','press_sequentially','tap','hover','type'}
 for name in ['test_unmatched_operator.py','keyboard_helpers.py']:
  tree=ast.parse((root/'frozen-protocol'/name).read_bytes());assert not any(isinstance(n,ast.Call) and isinstance(n.func,ast.Attribute) and n.func.attr in forbidden for n in ast.walk(tree))
 guard=(root/'frozen-protocol/conftest.py').read_text();assert 'forbid_non_keyboard_helpers' in guard and 'monkeypatch.setattr' in guard and 'Mouse' in guard and 'Touchscreen' in guard
 cleanup=read('fixture-cleanup.json');assert cleanup['exact_owned_fixture_removed'] and cleanup['resolved_task_root_bound'] and cleanup['reparse_points']==0 and not cleanup['primary_state_changed']
 assert read('run.json')['exit_code']==0 and not observed['human_accessibility_accepted'] and not observed['production_acceptance'] and not observed['real_tls_receiver_exercised']
 print(json.dumps(dict(application_source=source,protocol_freeze_commit=m['protocol_freeze_commit'],payload_hashes=len(m['files_sha256']),runtime_subtrees=8,production_asset_hashes=14,passed=4,failures=0,errors=0,skipped=0,warnings=0,selected_effects=4,selected_audit_records=sum(len(x['audit_records']) for x in rows['cases']),inspected_raw_pngs=12,human_accessibility_accepted=False,production_acceptance=False,scope='Unsigned offline retained Git/hash/AST/report/PNG-header/selected-row consistency only. No new browser/worker/API/receiver/SQL/model/CI/build/scan,pixel contrast recomputation or independent attestation.')))

if __name__=='__main__':main()
