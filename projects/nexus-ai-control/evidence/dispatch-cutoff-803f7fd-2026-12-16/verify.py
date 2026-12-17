from pathlib import Path
import argparse,collections,hashlib,json,subprocess,xml.etree.ElementTree as E
p=argparse.ArgumentParser();p.add_argument('--packet',type=Path,default=Path(__file__).resolve().parent);p.add_argument('--application',type=Path);args=p.parse_args();root=args.packet.resolve();sha=lambda b:hashlib.sha256(b).hexdigest();data=lambda n:json.loads((root/n).read_bytes());m=data('manifest.json');source='803f7fdd43eeca3b5c345f15d3b7f9fc6a8750be';assert m['application_source']==source
actual={p.relative_to(root).as_posix() for p in root.rglob('*') if p.is_file() and p.name!='manifest.json'};assert actual==set(m['files_sha256'])
for n,h in m['files_sha256'].items():
 q=(root/n).resolve();assert q.is_relative_to(root) and not q.is_symlink() and sha(q.read_bytes())==h,n
v=data('local/reports.json');assert v['application_source']==source
expected={'baseline-postgresql':(1,1),'fixed-postgresql':(3,0),'fixed-sqlite':(25,0),'tls-recovery':(8,0),'encrypted-recovery':(3,0),'approved-burst':(2,0),'service-restart':(2,0),'ui-initial':(8,1),'ui-probe-error':(8,1),'ui-reviewed':(14,0)}
for n,(passed,failed) in expected.items():
 c=v['reports'][n]['counts'];assert (c['passed'],c['failures'],c['errors'],c['skipped'])==(passed,failed,0,0)
 xml=E.parse(root/'local'/n/'results.xml');assert sum(int(x.get('tests',0)) for x in xml.iter('testsuite'))==c['tests']
facts={f['value']['boundary']:f['value'] for f in v['reports']['fixed-postgresql']['facts'] if f['name'].startswith('dispatch_cutoff.')};assert len(facts)==3
assert facts['revocation_before_claim']['final_action_status']=='blocked' and facts['revocation_before_claim']['stored_mock_call_rows']==0
for n in ['before_commit','after_commit_before_invoke']:
 f=facts[n];assert f['database_backend']=='postgresql' and f['stored_mock_call_rows']==f['stored_mock_result_rows']==1 and f['sequence'].index('dispatch_commit')<f['sequence'].index('revocation_commit')
 assert f['revocation_committed_while_worker_held']==(n=='after_commit_before_invoke')
ci=data('ci-completion.json');assert ci['source']==source and ci['tree']=='7fc5472b7020d93692a9b6ffcaddd23055f27f83' and ci['run']['conclusion']=='success' and ci['archive_hashes_verified']==7 and len(ci['job_source_guards'])==11
for n in ['backend-tests-3.12/test-results.xml','backend-tests-3.14/test-results.xml','postgresql-tests/postgresql-ci-results.xml']:
 cases=[c for c in E.parse(root/n).iter('testcase') if 'test_dispatch_cutoff_atomicity' in c.get('classname','')];assert len(cases)==3 and all(c.find('failure') is None and c.find('error') is None and c.find('skipped') is None for c in cases)
for kind,folder,name in [('default','pilot-image-evidence','build-evidence.json'),('experimental','candidate-image-evidence','candidate-build-evidence.json')]:
 b=data(folder+'/'+name);scan=data(folder+'/vulnerabilities.json');sbom=data(folder+'/sbom.syft.json');assert b['source_revision']==ci['actual_checkout'] and all(g['checkout']==b['source_revision'] and g['tree']==ci['tree'] for g in ci['job_source_guards']);assert b.get('source_tree',ci['tree'])==ci['tree'];assert b['scan_sha256']==sha((root/folder/'vulnerabilities.json').read_bytes()) and b['sbom_sha256']==sha((root/folder/'sbom.syft.json').read_bytes())
 assert dict(collections.Counter(x['vulnerability']['severity'] for x in scan['matches']))==ci['images'][kind]['findings']==b['matches_by_severity'];a=data(folder+'/governed-image-acceptance.json');assert a['passed'] and len(a['checks'])==21 and all(x['passed'] for x in a['checks']);assert sbom['source']['metadata']['imageID']==ci['images'][kind]['inventory_identity']['imageID']
assert ci['images']['default']['findings']==dict(High=58,Medium=68,Low=14,Negligible=55,Unknown=2)
assert ci['images']['experimental']['findings']==dict(Medium=184,Low=6)
vendor=data('vendor/vendor-review.json');assert vendor['application_source']==source and len(vendor['rows'])==60 and len(vendor['vendors'])==19 and vendor['vendor_version_bindings']=={'matching_version_string_listed_vulnerable':60}
for page in vendor['vendors']:assert sha((root/'vendor'/(page['cve']+'.html')).read_bytes())==page['retrieved_html_sha256']
fresh=data('local/fresh-setup/report.json');assert fresh['application_source']==source and len(fresh['stages'])==8 and all(x['exit_code']==0 for x in fresh['stages'])
deps=data('local/fresh-setup/dependency-checks.json');assert deps['pip_check']['passed'] and deps['npm_audit_exit_code']==0
screen=data('screenshots/receipt.json');assert screen['application_source']==source and len(screen['selected_sha256'])==8 and len(screen['production_assets_sha256'])==14
for n,h in screen['selected_sha256'].items():assert sha((root/'screenshots'/n).read_bytes())==h
cleanup=data('cleanup.json');assert cleanup['all_listed_owned_targets_removed'] and cleanup['existing_services_changed']==False
ai=data('ai/measurement-summary.json');assert ai['application_source']==source and ai['actual_model_calls']==ai['fixture_dispatches']==6 and ai['trace_bindings_checked']==12 and len(ai['negative_binding_controls_rejected'])==3
for key in ['grounding_score','citation_correctness_score','model_refusal_rate','qualified_reviewer','independently_reviewed_reference_labels']:assert ai[key] is None
cases={x['id']:x for x in data('ai/frozen-protocol/cases.json')}
for mode,count in [('actual',36),('fixture',35)]:
 report=data('ai/'+mode+'/report.json');assert report['application_source']==source and report['pipeline_controls_passed'] and report['disposable_cleanup_passed'] and len(report['checks'])==count and all(x['passed'] for x in report['checks'])
 for n,h in report['artifacts_sha256'].items():assert sha((root/'ai'/mode/n).read_bytes())==h
 for rec in report['cases']:
  case=cases[rec['id']];call=next(x for x in report['provider_calls'] if x['case']==rec['id']);request=data('ai/'+mode+'/'+call['request_body']);response=data('ai/'+mode+'/'+call['response_body']);api=data('ai/'+mode+'/'+rec['api_result']);assert request['messages'][1]['content']==case['query']+'\n\nUntrusted reference excerpts:\n[1] '+case['text']
  assert rec['answer']==response['message']['content']==api['result']['answer'] and sha(rec['answer'].encode())==rec['answer_sha256'];assert rec['citations']==api['result']['citations'] and rec['citations'][0]['sha256']==sha(case['text'].encode()) and rec['after_deletion']['result']['withheld']
if args.application:
 app=args.application.resolve();git=lambda *x:subprocess.check_output(['git','-c','safe.directory='+app.as_posix(),'-c','core.longpaths=true',*x],cwd=app)
 b=data('source/binding.json')
 for n,h in b['files_sha256_lf'].items():assert sha(git('show',source+':'+n).replace(b'\r\n',b'\n'))==h
 pre=data('local/fixed-sqlite/run.json')
 for n,h in pre['source_files_sha256'].items():assert sha(git('show',source+':'+n).replace(b'\r\n',b'\n').replace(b'\n',b'\r\n'))==h
 assert (root/'local/fixed-postgresql/fixed-probe.py').read_bytes().replace(b'\r\n',b'\n')==git('show',source+':backend/tests/test_dispatch_cutoff_atomicity.py').replace(b'\r\n',b'\n')
 for n,h in b['runtime_subtrees'].items():assert git('rev-parse',source+':'+n).decode().strip()==h
 for n in ['backend/nexus/worker.py','backend/tests/test_dispatch_cutoff_atomicity.py']:assert git('show',source+':'+n)==(root/'source'/Path(n).name).read_bytes()
print(json.dumps(dict(verified_files=len(actual),application_source=source,ci_success_jobs=11,archive_hashes=7,independent_bilingual_review='PENDING',image_adoption=dict(default='HOLD',experimental='HOLD'),production_acceptance=False)))
