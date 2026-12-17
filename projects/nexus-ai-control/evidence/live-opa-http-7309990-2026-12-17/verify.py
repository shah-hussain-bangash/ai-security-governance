"""Offline report/source/selected-row consistency; no test, SQL, network or binary execution."""
from pathlib import Path
from collections import Counter
import argparse,hashlib,json,subprocess,sys,xml.etree.ElementTree as E
if sys.flags.optimize:raise SystemExit("Run without -O")
p=argparse.ArgumentParser();p.add_argument('--application-checkout',type=Path);args=p.parse_args();r=Path(__file__).resolve().parent;sha=lambda x:hashlib.sha256(x).hexdigest();m=json.loads((r/'manifest.json').read_bytes());source='7309990cb39bea01586ea3fa5651871504814d56';assert m['application_source']==source
for n,h in m['files_sha256'].items():assert sha((r/n).read_bytes())==h,n
f=json.loads((r/'protocol/freeze-manifest.json').read_bytes());plan=json.loads((r/'protocol/protocol.json').read_bytes())
for n,h in f['files_sha256'].items():assert sha((r/'protocol'/n).read_bytes())==h
run=json.loads((r/'run.json').read_bytes());xml=E.parse(r/'results.xml');counts={k:sum(int(x.get(k,0)) for x in xml.iter('testsuite')) for k in ['tests','failures','errors','skipped']};assert counts==run['counts']==dict(tests=3,failures=0,errors=0,skipped=0) and run['application_source']==plan['application_source']==source
properties={x.get('name'):json.loads(x.get('value')) for x in xml.iter('property') if x.get('name','').startswith('live_opa.case.')};processes=[json.loads(x.get('value')) for x in xml.iter('property') if x.get('name','').startswith('live_opa.process.')];assert run['cases']==properties and run['processes']==processes and len(processes)==3 and all(x['ready'] and x['owned_direct_process_exited'] and x['loopback_only'] and x['telemetry_disabled'] for x in processes)
rows=json.loads((r/'selected-synthetic-rows.json').read_bytes())['cases'];assert len(rows)==3 and {x['decision'] for x in rows}=={'allow','require_approval','deny'}
for c in rows:
 assert len(c['actions'])==1;row=c['actions'][0];evidence=properties['live_opa.case.'+c['decision']];assert row['status']==evidence['status']=={'allow':'queued','require_approval':'awaiting_approval','deny':'denied'}[c['decision']] and row['attempts']==evidence['attempts']==evidence['receiver_effects']==0
 assert row['payload_hash']==evidence['payload_hash']==sha(json.dumps(row['envelope'],sort_keys=True,separators=(',',':'),ensure_ascii=True).encode()) and row['envelope']==evidence['envelope']
 assert len(c['approvals'])==(1 if c['decision']=='require_approval' else 0)
 if c['approvals']:assert c['approvals'][0]['status']=='pending' and c['approvals'][0]['payload_hash']==row['payload_hash'] and c['approvals'][0]['approver_id'] is None
 events=[x['event'] for x in c['audits']];assert events==evidence['audit_events'] and events.count('policy.'+c['decision'])==1 and 'execution.started' not in events
download=json.loads((r/'download.json').read_bytes());assert download['sha256']==download['vendor_checksum']==run['binary_sha256']==plan['binary']['sha256']=='100c670c28844018c8f5ed90e9fed4866f39eb03c79be59426dfd54ad79c9fc3';assert 'Version: 1.0.1' in (r/'version.txt').read_text(encoding='utf-8')
assert sha((r/'release-metadata.json').read_bytes())==download['release_metadata_sha256']
assert run['protocol_sha256']==sha((r/'protocol/protocol.json').read_bytes()) and sha((r/'protocol/test_live_opa_current.py').read_bytes())==plan['probe_sha256']
transform=json.loads((r/'report-transform.json').read_bytes());assert transform['public_sha256']==sha((r/'results.xml').read_bytes()) and transform['warnings']==1
skip=json.loads((r/'skip-register.json').read_bytes());assert skip['application_source']==source and skip['skipped_occurrences']==62 and skip['unique_test_names_with_skips']==26 and skip['unique_unexecuted_cases']==10
core=r.parent/'forced-surface-7309990-2026-12-17';cases={}
for name,h in skip['report_sha256'].items():
 raw=(core/name).read_bytes();assert sha(raw)==h;tree=E.fromstring(raw)
 cases[name]={x.get('classname','')+'.'+x.get('name',''):x for x in tree.iter('testcase')}
 expected={k:sum(int(x.get(k,0)) for x in tree.iter('testsuite')) for k in ['tests','failures','errors','skipped']};assert expected==skip['reported_counts'][name]
actual_skipped={key for report in cases.values() for key,x in report.items() if x.find('skipped') is not None};assert actual_skipped=={x['test'] for x in skip['cases']}
for c in skip['cases']:
 key=c['test'];expected_skips=[n for n,report in cases.items() if key in report and report[key].find('skipped') is not None];expected_passes=[n for n,report in cases.items() if key in report and all(report[key].find(x) is None for x in ['skipped','failure','error'])]
 assert set(expected_skips)=={x['report'] for x in c['skip_occurrences']} and set(expected_passes)==set(c['passing_other_reports']) and c['unexecuted_in_selected_hosted_reports']==(not expected_passes)
 for record in c['skip_occurrences']:assert cases[record['report']][key].find('skipped').get('message','')==record['reason']
assert sum(len(x['skip_occurrences']) for x in skip['cases'])==62 and sum(bool(x['passing_other_reports']) for x in skip['cases'])==16
assert Counter(x['group'] for x in skip['cases'] if x['unexecuted_in_selected_hosted_reports'])=={'real-ocr':1,'disposable-keycloak':6,'live-opa-http':3}
cleanup=json.loads((r/'cleanup.json').read_text(encoding='utf-8-sig'));assert cleanup['removed'] and cleanup['owned_processes_exited']==3 and cleanup['fixture_files']>=6 and cleanup['binary_bytes']==98898268
source_checked=False
if args.application_checkout:
 a=args.application_checkout.resolve()
 def git(*x):return subprocess.check_output(['git','-c','safe.directory='+a.as_posix(),*x],cwd=a)
 for n,h in plan['source_binding']['runtime_subtrees'].items():assert git('rev-parse','HEAD:'+n).decode().strip()==h
 for n,h in plan['source_binding']['files_sha256_lf'].items():assert sha(git('show','HEAD:'+n).replace(b'\r\n',b'\n'))==h
 assert sha(git('show','HEAD:'+plan['original_test_path']).replace(b'\r\n',b'\n'))==plan['original_test_sha256_lf']
 assert plan['protocol_frozen_before_execution'] and git('show',source+':'+plan['prior_probe_path'])==(r/'protocol/test_live_opa_current.py').read_bytes()
 source_checked=True
print(json.dumps(dict(application_source=source,payload_hashes=len(m['files_sha256']),local_passes=3,failures=0,errors=0,skips=0,hosted_skip_occurrences_preserved=62,distinct_hosted_skipped_cases=26,other_job_passes=16,hosted_unexecuted=10,local_opa_cases=3,pending_keycloak=6,pending_ocr=1,source_binding_checked=source_checked,production_acceptance=False)))
