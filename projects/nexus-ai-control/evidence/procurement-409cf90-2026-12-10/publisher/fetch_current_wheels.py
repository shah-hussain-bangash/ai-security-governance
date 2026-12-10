from pathlib import Path
from urllib.request import urlopen
from urllib.error import HTTPError
from urllib.parse import urlparse
import datetime,hashlib,json,zipfile
ROOT=Path(__file__).resolve().parents[2];HERE=Path(__file__).resolve().parent
config=json.loads((HERE/'workspace.json').read_text(encoding='utf-8'));temp=Path(config['workspace']);wheels=temp/'wheels';wheels.mkdir(exist_ok=False)
evidence=ROOT/'outputs/github-publication-evidence/409cf90'
manifest_path=evidence/'candidate-image-evidence/runtime-native-recovery.json';native=json.loads(manifest_path.read_text(encoding='utf-8'))['native_artifacts']
receipt={'head':'409cf909b45505c3028e57ade63c28e815c6a32c'}
build=json.loads((evidence/'candidate-image-evidence/candidate-build-evidence.json').read_text(encoding='utf-8'));assert build['source_revision']=='952e2d825e3da0154e4bebfb84565f2139e61e07';assert build['local_image_id']=='sha256:2acaecbfa31180cf3bf62501e7b9c14af870b589efe2a94e50ee4b3f51345d19'
prior=json.loads((ROOT/'outputs/nexus-security-publication/projects/nexus-ai-control/evidence/candidate-ci-2026-12-05.json').read_text(encoding='utf-8'))['native_artifact_provenance']['packages']
# Historical filenames are discovery hints only; registry data, files and signatures are checked anew.
lookup={p['package']:p['wheel_filename'] for p in prior}
lookup['Pillow']='pillow-13.0.0-cp314-cp314-manylinux_2_27_x86_64.manylinux_2_28_x86_64.whl'
policies={'numpy':'https://github.com/numpy/numpy-release','pypdfium2':'https://github.com/pypdfium2-team/pypdfium2','cryptography':'https://github.com/pyca/cryptography','psycopg-binary':'https://github.com/psycopg/psycopg','Pillow':'https://github.com/python-pillow/Pillow'}
rows=[]
for package in native['packages']:
 name=package['name'];version=package['version'];filename=lookup[name]
 metadata_url=f'https://pypi.org/pypi/{name}/{version}/json'
 with urlopen(metadata_url,timeout=30) as response:metadata_bytes=response.read()
 (HERE/(name+'-registry.json')).write_bytes(metadata_bytes);metadata=json.loads(metadata_bytes)
 matches=[x for x in metadata['urls'] if x['filename']==filename];assert len(matches)==1
 asset=matches[0];assert asset['packagetype']=='bdist_wheel';assert urlparse(asset['url']).scheme=='https' and urlparse(asset['url']).hostname=='files.pythonhosted.org'
 path=wheels/filename
 with urlopen(asset['url'],timeout=60) as response,path.open('wb') as output:
  while chunk:=response.read(1048576):output.write(chunk)
 digest=hashlib.sha256(path.read_bytes()).hexdigest();assert digest==asset['digests']['sha256']
 comparisons=[]
 with zipfile.ZipFile(path) as wheel:
  for f in package['files']:
   relative=f['path_in_environment'].split('/site-packages/',1)[1]
   member=wheel.getinfo(relative);assert member.file_size==f['size_bytes']
   with wheel.open(member) as stream:
    h=hashlib.sha256()
    while chunk:=stream.read(1048576):h.update(chunk)
   assert h.hexdigest()==f['sha256']
   comparisons.append({'path_in_environment':f['path_in_environment'],'wheel_member':relative,'sha256':f['sha256'],'size_bytes':f['size_bytes'],'matches_current_ci_measurement':True})
 provenance_url=f'https://pypi.org/integrity/{name}/{version}/{filename}/provenance'
 try:
  with urlopen(provenance_url,timeout=30) as response:status=response.status;provenance=response.read()
 except HTTPError as e:
  status=e.code;provenance=e.read()
 (HERE/(name+'-provenance.json')).write_bytes(provenance)
 rows.append({'package':name,'version':version,'filename':filename,'wheel_url':asset['url'],'wheel_sha256':digest,'wheel_size':path.stat().st_size,'wheel_path':str(path),'registry_url':metadata_url,'registry_sha256':hashlib.sha256(metadata_bytes).hexdigest(),'project_urls':metadata['info'].get('project_urls'),'provenance_url':provenance_url,'provenance_http_status':status,'provenance_sha256':hashlib.sha256(provenance).hexdigest(),'expected_repository':policies[name],'native_files':comparisons})
 print(json.dumps({'package':name,'files_matched':len(comparisons),'provenance_http_status':status}),flush=True)
assert sum(len(p['native_files']) for p in rows)==66
report={'checked_at_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'application_source':receipt['head'],'actual_ci_checkout':build['source_revision'],'image_id':build['local_image_id'],'manifest_sha256':hashlib.sha256(manifest_path.read_bytes()).hexdigest(),'packages':rows,'scope':'Rechecked registry digests and wheel bytes against fresh 409cf90 image CI measurements; not a fresh container measurement. No inspected wheel or native binary executed. Publisher verification is a separate subsequent step.'}
(HERE/'wheel-comparison.json').write_text(json.dumps(report,indent=2)+'\n',encoding='utf-8')
