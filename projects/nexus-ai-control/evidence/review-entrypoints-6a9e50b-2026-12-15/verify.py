"""Offline consolidated inventory audit. No tests,builds,network or release approval."""
from pathlib import Path
import argparse,hashlib,json,subprocess
p=argparse.ArgumentParser();p.add_argument('--packet',required=True);p.add_argument('--application',required=True);p.add_argument('--security',required=True);a=p.parse_args();packet=Path(a.packet).resolve();app=Path(a.application).resolve();sec=Path(a.security).resolve();sha=lambda b:hashlib.sha256(b).hexdigest()
def git(repo,*args):return subprocess.check_output(['git','-c','safe.directory='+repo.as_posix(),'-c','core.longpaths=true',*args],cwd=repo)
def data(n):return json.loads((packet/n).read_bytes())
m=data('manifest.json');assert len(m['files_sha256'])==5
for n,h in m['files_sha256'].items():
 q=(packet/n).resolve();assert q.parent==packet and sha(q.read_bytes())==h,n
b=data('binding.json');c=data('evidence-catalog.json');source=b['application_source'];assert source==m['application_source']=='6a9e50b14fcffe078f38d75bd3813ed90d6a4b44' and b['source_tree']==git(app,'rev-parse',source+'^{tree}').decode().strip()
raw=git(sec,'show',b['original_release_manifest']['security_revision']+':'+b['original_release_manifest']['path']);assert sha(raw)==b['original_release_manifest']['sha256'];original=json.loads(raw)
for n in ['application_source','source_tree','schema','console','product_subtrees','dependency_inputs_sha256','images','ci_actual_checkout']:assert b[n]==original[n],n
for n,h in b['product_subtrees'].items():assert git(app,'rev-parse','HEAD:'+n).decode().strip()==h==git(app,'rev-parse',source+':'+n).decode().strip(),n
for n,h in b['dependency_inputs_sha256'].items():assert sha(git(app,'show',source+':'+n))==h,n
assert len(c['packets'])==10 and len({row['path'] for row in c['packets']})==10
total=current=historical=0
for row in c['packets']:
 raw=git(sec,'show',row['security_revision']+':'+row['path']+'/manifest.json');assert sha(raw)==row['manifest_sha256'];manifest=json.loads(raw)
 assert manifest['application_source']==row['application_source'] and row['matches_current_product_source']==(row['application_source']==source)
 assert len(manifest['files_sha256'])==row['verified_file_hashes']
 for name,h in manifest['files_sha256'].items():assert not Path(name).is_absolute() and '..' not in Path(name).parts and sha(git(sec,'show',row['security_revision']+':'+row['path']+'/'+name))==h,(row['kind'],name)
 total+=row['verified_file_hashes']
 if row['matches_current_product_source']:current+=row['verified_file_hashes']
 else:historical+=row['verified_file_hashes']
assert total==c['retained_file_hashes_verified']==213 and current==c['current_source_file_hashes']==200 and historical==c['historical_file_hashes']==13
assert b['image_adoption']=={'default':'HOLD','experimental':'HOLD'} and b['all_findings']=='OPEN' and b['risk_acceptance'] is None and b['independent_bilingual_review']=='PENDING_BY_USER_DECISION' and b['production_acceptance'] is False
assert b['new_runtime_or_model_runs']==b['new_ci_build_scan_runs']==0
print(json.dumps(dict(audit='PASSED',application_source=source,packet_hashes=5,retained_file_hashes=total,current_source_hashes=current,historical_hashes=historical,packets=10,scope='Offline source/hash consistency only. Existing runtime counts and warnings retain separate scopes. No new runtime/model/CI/build/scan,independent attestation or production acceptance.')))
