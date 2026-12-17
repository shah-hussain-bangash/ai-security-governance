"""Offline retained publication-check records only; never verifies a signature or runs tools."""
from pathlib import Path
import argparse,base64,hashlib,json,subprocess,sys
if sys.flags.optimize:raise SystemExit('Run without -O')
p=argparse.ArgumentParser();p.add_argument('--security',type=Path);p.add_argument('--application',type=Path);args=p.parse_args();r=Path(__file__).resolve().parent;sha=lambda x:hashlib.sha256(x).hexdigest();data=lambda n:json.loads((r/n).read_bytes());m=data('manifest.json')
for n,h in m['files_sha256'].items():
 q=(r/n).resolve();assert q.is_relative_to(r) and not q.is_symlink() and sha(q.read_bytes())==h,n
plan=data('protocol.json');v=data('verification-v2.json');freeze=data('execution-freeze-v2.json');meta=data('cryptography-release.json');report=data('source-setup-report.json');binding=data('source-binding.json');assert plan['application_source']==v['application_source']==report['application_source']==binding['application_source']==m['application_source']=='7309990cb39bea01586ea3fa5651871504814d56'
assert v['checks_completed']==3 and v['unexpected_failures']==0 and v['expected_rejections']==2 and not v['target_runtime_installed_artifact_binding'] and not v['native_build_provenance_accepted'] and not v['production_acceptance']
assert plan['frozen_before_verification'] and freeze['frozen_before_verifier_execution'] and freeze['protocol_sha256']==sha((r/'protocol.json').read_bytes()) and freeze['bootstrap_sha256']==sha((r/'offline-bootstrap-v2.py').read_bytes())
artifact=next(x for x in meta['urls'] if x['filename']==plan['selected_filename']);assert artifact['digests']['sha256']==plan['selected_sha256']==v['selected_sha256']==freeze['original_sha256'] and artifact['size']==plan['selected_bytes']==3968981 and sha((r/'cryptography-release.json').read_bytes())==plan['release_metadata_sha256']
assert sha((r/'provenance.json').read_bytes())==plan['provenance_sha256'];provenance=data('provenance.json');assert len(provenance['attestation_bundles'])==1
bundle=provenance['attestation_bundles'][0];assert bundle['publisher']['repository']=='pyca/cryptography' and bundle['publisher']['workflow']=='pypi-publish.yml' and len(bundle['attestations'])==1
statement=json.loads(base64.b64decode(bundle['attestations'][0]['envelope']['statement']));assert statement['predicateType']=='https://docs.pypi.org/attestations/publish/v1' and statement['subject']==[{'name':plan['selected_filename'],'digest':{'sha256':plan['selected_sha256']}}]
transforms=data('log-transforms.json');cases={x['name']:x for x in v['cases']};assert set(cases)=={'original','wrong-repository','changed-wheel'}
for name,c in cases.items():
 assert c['expectation_met'] and c['actual_exit_code']==c['expected_exit_code']==(0 if name=='original' else 1);log=(r/c['log_file']).read_bytes();t=transforms[c['log_file']];assert sha(log)==t['public_sha256'] and c['log_sha256']==t['raw_private_sha256'] and b'Traceback' not in log
assert 'OK: '+plan['selected_filename'] in (r/cases['original']['log_file']).read_text() and 'expected "pyca/cryptography-unexpected-control"' in (r/cases['wrong-repository']['log_file']).read_text() and 'subject does not match distribution digest' in (r/cases['changed-wheel']['log_file']).read_text()
assert cases['changed-wheel']['artifact_sha256']==freeze['tampered_sha256']!=plan['selected_sha256'] and cases['wrong-repository']['repository_policy']==plan['wrong_repository_control']
history=data('initial-attempt/classification.json');assert history['startup_errors']==3 and history['actual_signature_checks_completed']==history['valid_negative_control_rejections']==0
for n in ['original.log','wrong-repository.log','changed-wheel.log']:
 text=(r/'initial-attempt'/n).read_bytes();assert b'TypeError: function() argument' in text and b'OK:' not in text and sha(text)==transforms['initial-attempt/'+n]['public_sha256']
assert v['tool_versions']=={'pypi-attestations':'0.0.32','sigstore':'4.6.0'} and len(v['loaded_root_receipts'])==2
for root in v['loaded_root_receipts']:assert root['sha256']==sha((r/'trusted-root.json').read_bytes()) and any('tuf-repo-cdn.sigstore.dev' in x for x in root['matches_embedded_sigstore_files'])
tool=data('tool-module-binding.json');assert len(tool['verification_modules'])==4 and all(x['matches_downloaded_official_tool_wheel'] for x in tool['verification_modules']) and next(x for x in tool['selected_tool_installs'] if x['name']=='cryptography')['sha256']==plan['selected_sha256']
assert 'cryptography==51.0.1' in report['installed_distributions'] and not any('wheel' in k or 'pip_report' in k for k in report);cleanup=data('cleanup.json');assert cleanup['removed'] and len(cleanup['roots'])==9 and all(x['removed'] and x['reparse_points']==0 for x in cleanup['roots'])
reportchecked=False
if args.security:
 sec=args.security.resolve();git=lambda *x:subprocess.check_output(['git','-c','safe.directory='+sec.as_posix(),*x],cwd=sec);assert git('show','621de83978ef57051ec38cdc80fd72793358930c:projects/nexus-ai-control/evidence/fresh-local-setup-7309990-2026-12-17/setup-report.json')==(r/'source-setup-report.json').read_bytes();reportchecked=True
sourcechecked=False
if args.application:
 app=args.application.resolve();git=lambda *x:subprocess.check_output(['git','-c','safe.directory='+app.as_posix(),*x],cwd=app)
 for n,h in binding['runtime_subtrees'].items():assert git('rev-parse','HEAD:'+n).decode().strip()==h
 for n,h in binding['files_sha256_lf'].items():assert sha(git('show','HEAD:'+n).replace(b'\r\n',b'\n'))==h
 sourcechecked=True
print(json.dumps(dict(application_source=m['application_source'],payload_hashes=len(m['files_sha256']),retained_final_checks=3,retained_expected_rejections=2,retained_initial_startup_errors=3,signature_verification_rerun=False,publication_predicate_only=True,installed_NEXUS_artifact_bound=False,native_build_accepted=False,original_setup_report_checked=reportchecked,source_binding_checked=sourcechecked,cleanup_verified=True,images='HOLD/HOLD',production_acceptance=False)))
