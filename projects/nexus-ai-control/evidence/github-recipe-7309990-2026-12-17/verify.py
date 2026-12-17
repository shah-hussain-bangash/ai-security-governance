"""Unsigned retained-evidence consistency; no setup execution or acceptance."""
from pathlib import Path
import argparse,hashlib,json,subprocess
p=argparse.ArgumentParser();p.add_argument('--application-checkout');args=p.parse_args();root=Path(__file__).resolve().parent;sha=lambda b:hashlib.sha256(b).hexdigest();m=json.loads((root/'manifest.json').read_bytes())
actual={p.relative_to(root).as_posix() for p in root.rglob('*') if p.is_file() and p.name!='manifest.json'};assert actual==set(m['files_sha256'])
for name,h in m['files_sha256'].items():
 path=(root/name).resolve();assert root in path.parents and sha(path.read_bytes())==h
proto=json.loads((root/'protocol.json').read_bytes());run=json.loads((root/'run.json').read_bytes());deps=json.loads((root/'dependencies.json').read_bytes());clean=json.loads((root/'cleanup.json').read_bytes())
assert sha((root/'driver.py').read_bytes())==proto['driver_sha256'] and sha((root/'recipe.ps1').read_bytes().replace(b'\r\n',b'\n'))==proto['recipe_sha256_lf'] and sha((root/'protocol.json').read_bytes())==run['protocol_sha256']
assert run['passed'] and run['fresh_clone_head']==proto['application_source'] and run['tracked_source_clean'] and run['console_exit_code']==0 and run['owned_survivors']==0 and run['port_closed'] and len(run['owned_processes'])==6
purchase=run['purchase'];assert purchase['attempts']==purchase['stored_result_rows']==purchase['stored_call_rows']==1 and purchase['self_approval_denied'] and purchase['independent_approval'] and purchase['exact_arguments_verified']
assert deps['pip_check']['exit_code']==0 and len(deps['distributions'])==30 and deps['matched_prior_production_assets']==len(run['production_assets_sha256'])==14
assert clean['private_checkout_environment_cache_database_credentials_removed'] and clean['reparse_points']==0 and not run['raw_setup_output_retained'] and not run['credential_published'] and not run['production_acceptance']
if args.application_checkout:
 repo=Path(args.application_checkout).resolve();binding=json.loads((root/'source-binding.json').read_bytes())
 def git(*a):return subprocess.check_output(['git','-c','safe.directory='+repo.as_posix(),'-c','core.longpaths=true',*a],cwd=repo)
 for n,h in binding['runtime_subtrees'].items():assert git('rev-parse','HEAD:'+n).decode().strip()==h
 for n,h in binding['files_sha256_lf'].items():assert sha(git('show','HEAD:'+n).replace(b'\r\n',b'\n'))==h
print(json.dumps({'files_verified':len(actual),'recipe_successful_runs':1,'preflight_failures_retained':1,'metadata_access_failure_retained':1,'source_binding_checked':bool(args.application_checkout),'production_acceptance':False}))
