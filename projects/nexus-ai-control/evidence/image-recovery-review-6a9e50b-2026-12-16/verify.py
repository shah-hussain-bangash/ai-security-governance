"""Offline evidence/image-availability scope audit; no image loading,network or tests."""
from pathlib import Path,PurePosixPath
import argparse,hashlib,json,subprocess,zipfile
p=argparse.ArgumentParser();p.add_argument('--packet',required=True);p.add_argument('--application',required=True);p.add_argument('--security',required=True);p.add_argument('--archives');a=p.parse_args();packet=Path(a.packet).resolve();app=Path(a.application).resolve();sec=Path(a.security).resolve();sha=lambda b:hashlib.sha256(b).hexdigest()
def git(repo,*args):return subprocess.check_output(['git','-c','safe.directory='+repo.as_posix(),'-c','core.longpaths=true',*args],cwd=repo)
def data(n):return json.loads((packet/n).read_bytes())
m=data('manifest.json');r=data('recovery-review.json');inventory=data('artifact-inventory.json');source=r['application_source'];assert source==m['application_source']=='6a9e50b14fcffe078f38d75bd3813ed90d6a4b44' and len(m['files_sha256'])==5
for n,h in m['files_sha256'].items():
 f=(packet/n).resolve();assert f.parent==packet and sha(f.read_bytes())==h,n
assert git(app,'rev-parse',source+'^{tree}').decode().strip()==r['source_tree']
for n,h in r['source_files_sha256'].items():assert sha(git(app,'show',source+':'+n))==h,n
for n,h in r['product_subtrees'].items():assert git(app,'rev-parse','HEAD:'+n).decode().strip()==h==git(app,'rev-parse',source+':'+n).decode().strip(),n
b=r['ci_binding'];raw=git(sec,'show',b['security_revision']+':'+b['path']);assert sha(raw)==b['sha256'];ci=json.loads(raw);assert ci['source']==source and ci['tree']==r['source_tree'] and ci['images']==r['images'] and ci['actual_checkout']==b['actual_checkout'] and ci['run']['id']==inventory['run_id']==49277467252
b=r['docker_access_binding'];raw=git(sec,'show',b['security_revision']+':'+b['path']);assert sha(raw)==b['sha256'];access=json.loads(raw);assert access['elevated_readonly_retry']['exit_code']==0 and len(access['image_lookups'])==3 and all(x['result']=='No such image' for x in access['image_lookups'])
old={x['id']:x for x in ci['artifacts']};assert len(inventory['artifacts'])==len(old)==7;checked=0;members=0
for row in inventory['artifacts']:
 assert row['source']==source and not row['expired'] and row['id'] in old
 for n in ['name','size_in_bytes','digest','created_at']:assert row[n]==old[row['id']][n]
 assert not row['image_archive_or_layer_indicators']
 for item in row['members']:
  q=PurePosixPath(item['path']);assert not q.is_absolute() and '..' not in q.parts and q.suffix in ['.json','.xml']
 members+=len(row['members'])
 if a.archives:
  root=Path(a.archives).resolve();path=(root/row['cache_archive_filename']).resolve();assert path.parent==root;raw=path.read_bytes();assert 'sha256:'+sha(raw)==row['digest'] and len(raw)==row['size_in_bytes']
  with zipfile.ZipFile(path) as z:
   actual=[dict(path=i.filename,size_bytes=i.file_size,sha256=sha(z.read(i))) for i in z.infolist() if not i.is_dir()];assert actual==row['members']
  checked+=1
assert members==r['observations']['total_files']==18 and r['observations']['image_archive_or_layer_indicators']==0
assert r['new_runtime_tests']==r['new_downloads']==r['new_build_scan_model_runs']==0 and r['production_acceptance'] is False and r['risk_acceptance'] is None and r['image_adoption']=={'default':'HOLD','experimental':'HOLD'}
print(json.dumps(dict(audit='PASSED',application_source=source,packet_hashes=5,artifact_inventory_rows=7,retained_json_xml_files=18,archive_hashes_rechecked=checked,archive_byte_check='VERIFIED_LOCAL_CACHE' if checked else 'NOT_RUN_ARCHIVES_NOT_SUPPLIED',image_export_or_layer_indicators=0,proposal='DOCUMENTED_ONLY',new_runtime_tests=0,scope='Offline source/inventory/hash audit;not independent image reproducibility/native/risk or production acceptance. Scope excludes other runs/registries/contexts/backups.')))
