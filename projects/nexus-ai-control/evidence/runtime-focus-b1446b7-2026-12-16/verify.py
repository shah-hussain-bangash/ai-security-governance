"""Offline consistency checks only; no app, network, install, model or database calls."""
from pathlib import Path
import argparse,collections,hashlib,json,subprocess,xml.etree.ElementTree as E

def main():
 p=argparse.ArgumentParser();p.add_argument('--security',type=Path,required=True);p.add_argument('--application',type=Path,required=True);a=p.parse_args();sec=a.security.resolve();app=a.application.resolve();folder='projects/nexus-ai-control/evidence/runtime-focus-b1446b7-2026-12-16';packet=sec/folder;sha=lambda b:hashlib.sha256(b).hexdigest()
 def read(n):return json.loads((packet/n).read_bytes())
 def git(repo,*args):return subprocess.check_output(['git','-c','safe.directory='+repo.as_posix(),'-c','core.longpaths=true',*args],cwd=repo)
 manifest=read('manifest.json');assert manifest['application_source']=='b1446b761433e6b5e4e0bcd75f51127e37aa7c4b'
 assert {p.relative_to(packet).as_posix() for p in packet.rglob('*') if p.is_file() and p.name!='manifest.json'}==set(manifest['files_sha256'])
 for n,h in manifest['files_sha256'].items():
  target=packet/n;assert target.resolve().is_relative_to(packet) and not target.is_symlink() and sha(target.read_bytes())==h,n
  assert sha(git(sec,'show','HEAD:'+folder+'/'+n))==h,n
 assert sha(git(sec,'show','HEAD:'+folder+'/manifest.json'))==sha((packet/'manifest.json').read_bytes())
 binding=read('source/binding.json');source=binding['source'];assert git(app,'rev-parse',source+'^{tree}').decode().strip()==binding['tree']
 for n,h in binding['runtime_subtrees'].items():assert git(app,'rev-parse','HEAD:'+n).decode().strip()==h==git(app,'rev-parse',source+':'+n).decode().strip()
 for n,h in binding['files_sha256_lf'].items():assert sha(git(app,'show','HEAD:'+n).replace(b'\r\n',b'\n'))==h==sha(git(app,'show',source+':'+n).replace(b'\r\n',b'\n'))
 for ancestor in binding['required_stack_ancestors']:assert subprocess.run(['git','-c','safe.directory='+app.as_posix(),'merge-base','--is-ancestor',ancestor,source],cwd=app,capture_output=True).returncode==0
 pr=binding['pr119_regression'];assert sha(git(app,'show',source+':'+pr['path']).replace(b'\r\n',b'\n'))==pr['canonical_sha256']
 assert binding['schema']==12 and binding['console']=='0.16.2'
 ci=read('ci-completion.json');assert ci['source']==source and ci['tree']==binding['tree'] and ci['run']['conclusion']=='success' and ci['run']['id']==49746730370
 assert len(ci['job_source_guards'])==11 and ci['archive_hashes_verified']==len(ci['artifacts'])==7
 assert all(x['conclusion']=='success' and x['checkout']==ci['actual_checkout'] and x['tree']==binding['tree'] for x in ci['job_source_guards'])
 expected={'backend-tests-3.12/test-results.xml':(2768,22),'backend-tests-3.14/test-results.xml':(2768,22),'browser-tests/browser-results.xml':(88,0),'windows-local-tests/windows-local-results.xml':(22,1),'postgresql-tests/postgresql-ci-results.xml':(2749,17),'postgresql-tests/postgresql-recovery-ci-results.xml':(24,0)}
 for n,(passed,skipped) in expected.items():
  root=E.fromstring((packet/n).read_bytes());counts={k:sum(int(x.get(k,0)) for x in root.iter('testsuite')) for k in ['tests','failures','errors','skipped']};assert counts['failures']==counts['errors']==0 and counts['skipped']==skipped and counts['tests']-skipped==passed
  assert counts=={k:ci['reports'][n]['counts'][k] for k in counts}
 assert len(ci['reports']['browser-tests/browser-results.xml']['runtime_focus_cases'])==2
 front=read('frontend-summary.json');assert front['application_source']==source and len(front['records'])==2
 for item in front['records']:assert item['counts']=={'tests':219,'pass':219,'fail':0,'cancelled':0,'skipped':0,'todo':0}
 local=read('local/reports.json');assert local['application_source']==source
 local_expected={'broad-baseline':(0,4),'light-baseline':(0,2),'fixed-working':(5,0),'keyboard':(14,0),'stale-cancel':(4,0),'tls-recovery':(8,0),'encrypted-recovery':(3,0),'approved-burst':(2,0),'service-restart':(2,0),'unknown-restart':(1,0),'inflight-crash':(1,0)}
 assert set(local['reports'])==set(local_expected)
 for n,report in local['reports'].items():
  raw=(packet/'local'/n/'results.xml').read_bytes();assert sha(raw)==report['sanitized_report_sha256'];root=E.fromstring(raw)
  assert report['counts']['errors']==report['counts']['skipped']==0 and (report['counts']['passed'],report['counts']['failures'])==local_expected[n]
  assert {k:sum(int(x.get(k,0)) for x in root.iter('testsuite')) for k in ['tests','failures','errors','skipped']}=={k:report['counts'][k] for k in ['tests','failures','errors','skipped']}
  if n not in ['broad-baseline','light-baseline']:assert report['counts']['failures']==0
 assert local['reports']['broad-baseline']['counts']['failures']==4 and local['reports']['light-baseline']['counts']['failures']==2
 fixed=[x['value'] for x in local['reports']['fixed-working']['facts'] if x['name'].startswith('runtime_focus.')];assert len(fixed)==2
 assert all(o['contrast_ratio']>=3 and o['computed']['outline'][:3]==[29,78,216] for x in fixed for o in x['observations'])
 for kind,foldername,receipt in [('default','pilot-image-evidence','build-evidence.json'),('experimental','candidate-image-evidence','candidate-build-evidence.json')]:
  build=read(foldername+'/'+receipt);scan=read(foldername+'/vulnerabilities.json');accept=read(foldername+'/governed-image-acceptance.json');assert build['source_revision']==ci['actual_checkout'] and build['local_image_id']==ci['images'][kind]['image']
  assert sha((packet/foldername/'vulnerabilities.json').read_bytes())==build['scan_sha256'] and sha((packet/foldername/'sbom.syft.json').read_bytes())==build['sbom_sha256']
  assert dict(collections.Counter(x['vulnerability']['severity'] for x in scan['matches']))==build['matches_by_severity'] and accept['passed'] and len(accept['checks'])==21 and all(x['passed'] for x in accept['checks'])
  assert read(foldername+'/sbom.syft.json')['source']['metadata']['imageID']==ci['images'][kind]['inventory_identity']['imageID']
  assert read('image-delta.json')[kind]['adoption']=='HOLD' and read('image-delta.json')[kind]['all_findings']=='OPEN'
 vendor=read('vendor/vendor-review.json');assert vendor['application_source']==source and len(vendor['rows'])==65 and len(vendor['vendors'])==24 and vendor['vendor_version_bindings']=={'matching_version_string_listed_vulnerable':65}
 for page in vendor['vendors']:assert sha((packet/'vendor'/(page['cve']+'.html')).read_bytes())==page['retrieved_html_sha256']
 experimental=read('vendor/experimental-added/review.json');assert experimental['application_source']==source and len(experimental['records'])==2 and len(experimental['new_experimental_scan_matches'])==7 and experimental['adoption']=='HOLD'
 for page in experimental['records']:assert sha((packet/'vendor/experimental-added'/(page['cve']+'.html')).read_bytes())==page['retrieved_html_sha256'] and all(x['status']=='Needs evaluation' for x in page['selected_rows'])
 ai=read('ai/attempt-status.json');assert ai['application_source']==source and ai['status']=='INTERRUPTED_AND_ARTIFACT_INTEGRITY_FAILED' and not ai['fixture_evidence_accepted'] and ai['actual_valid_complete_trace_count']==0 and ai['retries_or_resampling']==0
 for n in ['actual_usage','actual_http_latency','actual_api_latency','grounding_score','citation_correctness_score','model_refusal_rate','qualified_reviewer','independently_reviewed_reference_labels']:assert ai[n] is None
 assert read('ai/pending-independent-review.json')['status']=='PENDING_BY_USER_DECISION'
 for f in ai['files']:assert sha((packet/'ai'/f['published_relative_path']).read_bytes())==f['sha256']
 screenshots=read('screenshots/receipt.json');assert screenshots['application_source']==source and len(screenshots['selected_sha256'])==12
 for n,h in screenshots['selected_sha256'].items():assert sha((packet/'screenshots'/n).read_bytes())==h
 cleanup=read('local/owned-cleanup.json');assert len(cleanup['targets'])==15 and all(x['status']=='removed' for x in cleanup['targets'])
 fresh=read('local/fresh-setup/report.json');deps=read('local/fresh-setup/dependency-checks.json');assert fresh['application_source']==source and len(fresh['stages'])==8 and all(x['exit_code']==0 for x in fresh['stages']) and deps['pip_check']['passed'] and deps['fresh_production_assets_match_fixed_working_build'] and fresh['production_assets_sha256']==screenshots['production_assets_sha256']
 print(json.dumps(dict(application_source=source,payload_file_hashes=len(manifest['files_sha256']),runtime_subtrees=len(binding['runtime_subtrees']),ci_source_guards=11,retained_archive_receipts=7,selected_screenshots=12,ai_attempt_incomplete=True,images_hold=True,scope='Unsigned offline consistency check of retained evidence and committed bytes;not new runtime/archive download/scan,independent review or production acceptance.')))

if __name__=='__main__':main()
