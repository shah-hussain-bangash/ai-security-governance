from pathlib import Path
import argparse,hashlib,json,subprocess,xml.etree.ElementTree as E
p=argparse.ArgumentParser();p.add_argument('--packet',type=Path,default=Path(__file__).resolve().parent);p.add_argument('--application',type=Path);args=p.parse_args();root=args.packet.resolve();sha=lambda b:hashlib.sha256(b).hexdigest();data=lambda n:json.loads((root/n).read_bytes());m=data('manifest.json');assert m['application_source']=='803f7fdd43eeca3b5c345f15d3b7f9fc6a8750be'
files={p.relative_to(root).as_posix() for p in root.rglob('*') if p.is_file() and p.name!='manifest.json'};assert files==set(m['files_sha256'])
for n,h in m['files_sha256'].items():
 q=(root/n).resolve();assert q.is_relative_to(root) and not q.is_symlink() and sha(q.read_bytes())==h
v=data('validation.json');assert v['counts']==dict(tests=4,passed=4,failures=0,errors=0,skipped=0);protocol=data('protocol.json');assert protocol['protocol_written_before_execution'] and len(protocol['production_assets_sha256'])==14 and protocol['expected_cases']==4
for n,h in protocol['files_sha256'].items():assert sha((root/'probes'/n).read_bytes())==h
facts=[json.loads(x.get('value')) for x in E.parse(root/'results.xml').iter('property') if x.get('name','').startswith('keyboard_stop.')];assert len(facts)==4
assert {(f['width'],f['theme']) for f in facts}=={(320,'light'),(320,'dark'),(1440,'light'),(1440,'dark')}
for f in facts:
 assert [x['status'] for x in f['cancel_confirmation_attempts']]==[409,200];assert f['cancel_confirmation_attempts'][0]['error_code']=='STALE_VERSION' and f['cancel_confirmation_attempts'][0]['expected_version']==f['initial_version']
 assert f['cancel_confirmation_attempts'][1]['expected_version']==f['peer_pause_version']==f['initial_version']+1 and f['final_version']==f['initial_version']+2
 assert f['run_status']=='cancelled' and f['purchase_attempts']==f['purchase_results']==0 and f['total_mock_calls']==f['supplier_results']==1 and not f['page_errors']
 assert not f['command_payload_interception'] and not f['database_clock_or_worker_behavior_patched'];assert any(x['live_version']==f['peer_pause_version'] and x['delivered_version']==f['initial_version'] for x in f['deliberate_stale_list_delivery'])
rows=data('stored-effects.json')['cases'];assert len(rows)==4
for f in rows:
 assert f['run']['status']=='cancelled' and f['run']['cancel_requested']==1 and f['purchase']['status']=='cancelled' and f['purchase']['attempts']==0
 assert f['approval']['status']=='cancelled' and f['approval']['approver_id'] is None and f['pause_audit_count']==f['cancel_audit_count']==1 and f['purchase_execution_audit_count']==0 and f['supplier_result_count']==f['receiver_call_count']==1 and f['purchase_result_count']==0
assert len(v['selected_captures_sha256'])==4 and data('cleanup.json')['owned_fixture_root_removed']
for n,h in v['selected_captures_sha256'].items():assert sha((root/'captures'/n).read_bytes())==h
initial=E.parse(root/'initial/results.xml');assert sum(int(x.get('tests',0)) for x in initial.iter('testsuite'))==3 and sum(int(x.get('failures',0)) for x in initial.iter('testsuite'))==1 and v['initial_unexecuted']==1
if args.application:
 app=args.application.resolve();git=lambda *a:subprocess.check_output(['git','-c','safe.directory='+app.as_posix(),'-c','core.longpaths=true',*a],cwd=app)
 for n,h in protocol['source_files_sha256_lf'].items():assert sha(git('show',m['application_source']+':'+n).replace(b'\r\n',b'\n'))==h
 for n in ['backend','frontend','scripts','.github/workflows','infra']:assert git('rev-parse','HEAD:'+n)==git('rev-parse',m['application_source']+':'+n)
print(json.dumps(dict(application_source=m['application_source'],verified_files=len(files),passed=4,failures_errors_skips=0,forced_stale_rejections=4,explicit_fresh_review_cancellations=4,purchase_effects=0,independent_bilingual_review='PENDING',production_acceptance=False)))
