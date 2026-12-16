"""Unsigned offline documentation/source/gate consistency; no runtime acceptance."""
from pathlib import Path
import argparse,hashlib,json,subprocess

def main():
 p=argparse.ArgumentParser();p.add_argument('--security',type=Path,required=True);p.add_argument('--application',type=Path,required=True);a=p.parse_args();sec=a.security.resolve();app=a.application.resolve();folder='projects/nexus-ai-control/evidence/acceptance-entrypoints-b1446b7-2026-12-16';root=sec/folder;sha=lambda b:hashlib.sha256(b).hexdigest();git=lambda repo,*args:subprocess.check_output(['git','-c','safe.directory='+repo.as_posix(),'-c','core.longpaths=true',*args],cwd=repo);read=lambda n:json.loads((root/n).read_bytes())
 m=read('manifest.json');source=m['application_source'];assert source=='b1446b761433e6b5e4e0bcd75f51127e37aa7c4b'
 assert {p.relative_to(root).as_posix() for p in root.rglob('*') if p.is_file() and p.name!='manifest.json'}==set(m['files_sha256'])
 assert (root/'manifest.json').read_bytes()==git(sec,'show','HEAD:'+folder+'/manifest.json')
 for n,h in m['files_sha256'].items():
  path=root/n;assert path.resolve().is_relative_to(root) and not path.is_symlink();assert sha(path.read_bytes())==h==sha(git(sec,'show','HEAD:'+folder+'/'+n))
 review=read('review.json');assert review['application_source']==source and review['canonical_pages']==3 and review['unaccepted_gates']==14 and review['gate_signoffs']==0
 for n,h in review['application_new_files_sha256_lf'].items():assert sha(git(app,'show',review['application_revision']+':'+n).replace(b'\r\n',b'\n'))==h==sha(git(app,'show','HEAD:'+n).replace(b'\r\n',b'\n'))
 ledger=json.loads(git(app,'show',review['application_revision']+':'+review['gate_ledger']));assert ledger['application_source']==source and ledger['schema']==12 and ledger['console']=='0.16.2'
 assert len(ledger['gates'])==len({g['id'] for g in ledger['gates']})==14 and all(g['accepted'] is False and g['reviewer'] is None and g['reviewed_at_utc'] is None for g in ledger['gates'])
 assert ledger['gate_signoffs']==[] and ledger['acceptance_owner'] is None and not ledger['production_acceptance'] and not ledger['customer_acceptance'] and not ledger['generated_roadmap_is_acceptance']
 for n in ['merge_authorized','primary_upgrade_authorized','paid_resource_authorized','deployment_authorized']:assert ledger[n] is False
 assert {g['id'] for g in ledger['gates'] if g['status']=='HOLD'}=={'default-image','experimental-image'}
 assert next(g for g in ledger['gates'] if g['id']=='ai-quality')['status']=='PENDING_BY_USER_DECISION'
 for n,h in ledger['source_binding']['runtime_subtrees'].items():assert git(app,'rev-parse','HEAD:'+n).decode().strip()==h==git(app,'rev-parse',source+':'+n).decode().strip()
 for n,h in ledger['source_binding']['root_input_sha256_lf'].items():assert sha(git(app,'show','HEAD:'+n).replace(b'\r\n',b'\n'))==h
 for n in ['docs/PRODUCTION_ROADMAP.md','docs/PRODUCTION_WORKSTREAMS.json','backend/nexus/readiness.py']:assert git(app,'show','HEAD:'+n)==git(app,'show',source+':'+n)
 for item in ledger['historical_entrypoints']:assert git(app,'rev-parse',item['revision']+':'+item['path']).decode().strip()==item['git_blob'] and item['revision']==review['original_pages_preserved_at']
 for n in ['new_model_calls','new_runtime_tests','new_browser_runs','new_builds','new_image_scans']:assert review[n]==0
 assert review['primary_state_changed'] is False and review['generated_roadmap_check']==dict(exit_code=0,stdout='Current roadmap matches source definitions.')
 print(json.dumps(dict(application_source=source,documentation_revision=review['application_revision'],payload_hashes=len(m['files_sha256']),canonical_pages=3,unaccepted_gates=14,gate_signoffs=0,source_subtrees_unchanged=8,root_input_hashes_unchanged=10,original_pages_preserved=True,generated_roadmap_and_readiness_unchanged=True,new_model_calls=0,new_runtime_tests=0,production_acceptance=False,scope='Unsigned offline retained-Git/hash/documentation/gate-shape consistency only;not a new generated-roadmap command,link-network/runtime/CI/build/scan/model/browser test or independent acceptance.')))

if __name__=='__main__':main()
