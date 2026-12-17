"""Offline source/protocol/report consistency;no new browser/model/image or acceptance run."""
from pathlib import Path
import argparse,hashlib,json,subprocess,xml.etree.ElementTree as E,ast
p=argparse.ArgumentParser();p.add_argument('--application',required=True);p.add_argument('--security',required=True);p.add_argument('--packet',required=True);a=p.parse_args();app=Path(a.application);sec=Path(a.security);packet=Path(a.packet);sha=lambda b:hashlib.sha256(b).hexdigest();git=lambda repo,*args:subprocess.check_output(['git','-c','safe.directory='+repo.as_posix(),*args],cwd=repo)
m=json.loads((packet/'manifest.json').read_bytes())
for n,h in m['files_sha256'].items():assert (packet/n).resolve().is_relative_to(packet.resolve()) and sha((packet/n).read_bytes())==h,n
b=json.loads((packet/'source-binding.json').read_bytes());v=json.loads((packet/'validation.json').read_bytes());receipt=json.loads((packet/'capture-receipt.json').read_bytes());assert m['application_source']==b['application_source']==v['application_source']==receipt['application_source']
assert b['source_tree']==git(app,'rev-parse',b['application_source']+'^{tree}').decode().strip()
for n,t in b['source_subtrees'].items():assert git(app,'rev-parse','HEAD:'+n).decode().strip()==t==git(app,'rev-parse',b['application_source']+':'+n).decode().strip()
for n,h in b['dependencies_sha256'].items():assert sha(git(app,'show',b['application_source']+':'+n))==h
ci=git(sec,'show',b['existing_ci_security_revision']+':'+b['existing_ci_path']);assert sha(ci)==b['existing_ci_sha256'] and json.loads(ci)['source']==b['application_source']
for version in ['v1','v2']:
 protocol=json.loads((packet/('protocol-'+version+'.json')).read_bytes())
 for n,h in protocol['files_sha256'].items():assert sha((packet/(version+'-probes')/n).read_bytes())==h
 for n in protocol['files_sha256']:
  if n=='conftest.py':continue
  tree=ast.parse((packet/(version+'-probes')/n).read_text(encoding='utf-8'));bad=[x.func.attr for x in ast.walk(tree) if isinstance(x,ast.Call) and isinstance(x.func,ast.Attribute) and x.func.attr in {'focus','click','dblclick','fill','select_option','scroll_into_view_if_needed','dispatch_event','press_sequentially','tap','type'}];assert not bad
for label,passed,failed in [('operator',1,1),('operator_v2',4,0),('routes',10,0),('guard_controls',4,0)]:
 tree=E.parse(packet/(label+'.xml')).getroot();counts={k:sum(int(x.get(k,0)) for x in tree.iter('testsuite')) for k in ['tests','failures','errors','skipped']};assert counts==dict(tests=passed+failed,failures=failed,errors=0,skipped=0);assert v['reports'][label]['warnings']==0
assert v['final_workflow_cases']==14 and v['final_helper_controls']==4 and v['final_failures_errors_skips_warnings']==0 and v['baseline']['unexecuted_combinations']==2
for f in v['complete_routes']:assert f['run_status']=='succeeded' and f['business_status']=='verified' and f['checkpoints']==5 and f['purchase_attempts']==f['supplier_results']==f['purchase_results']==1 and f['total_mock_calls']==2 and f['independent_reviewer'] and not f['page_errors']
for f in v['stopped_routes']:assert f['purchase_attempts']==f['purchase_results']==0 and f['supplier_results']==f['total_mock_calls']==1 and f['independent_reviewer'] and not f['page_errors']
for f in v['operator_routes']:assert f['final_status']=='verified' and f['original_fingerprint_and_audit_ids_preserved'] and f['business_rows_byte_identical'] and f['stored_result_rows']==f['stored_call_rows']==f['attempts']==1 and f['owner_ui_reconcile_status']==200 and f['approver_auditor_reconcile_disabled_and_skipped_by_tab'] and f['escape_returns_focus'] and f['automatic_reconcile_close_returns_focus'] and not f['page_errors']
for f in v['helper_controls']:assert f['null_instance_only'] and f['blocked_before_browser_action']
assert v['modal_traversal_checks']==v['selected_ax_snapshots']==12 and v['empty_native_datetime_focus_samples']==28 and len(receipt['production_assets_sha256'])==14 and len(receipt['files_sha256'])==8
for n,h in receipt['files_sha256'].items():assert sha((packet/'selected-captures'/n).read_bytes())==h
assert json.loads((packet/'cleanup.json').read_bytes())['removed_count']==3 and v['manual_screen_reader_independent_full_accessibility']=='PENDING' and v['both_images']=='HOLD'
print(json.dumps(dict(audit='PASSED',application_source=b['application_source'],packet_hashes_verified=len(m['files_sha256']),final_workflow_cases=14,separate_guard_controls=4,final_failures_errors_skips_warnings=0,retained_baseline_passes=1,retained_baseline_failures=1,baseline_unexecuted=2,selected_capture_hashes_verified=8,modal_checks=12,selected_ax_snapshots=12,native_focus_samples=28,product_inputs_unchanged=True,new_ci_image_scan_model_runs=0,full_manual_accessibility='PENDING',both_images='HOLD',scope='Offline consistency only;not new tests,pixel/contrast measurement,human/AT/independent or production acceptance.')))
