"""Read exact downloaded .deb files as data; no installation or program/script execution."""
from pathlib import Path,PurePosixPath
import hashlib,io,json,re,tarfile
import argparse
if not __debug__:raise SystemExit('Run without Python -O; assertion checks are required')
parser=argparse.ArgumentParser(description=__doc__);parser.add_argument('--archives',type=Path,required=True);parser.add_argument('--sbom',type=Path,required=True);parser.add_argument('--output',type=Path,required=True);args=parser.parse_args()
folder=args.archives.resolve();here=args.output.resolve().parent
if args.output.exists():raise SystemExit('Output exists; choose a new path')
sbom_raw=args.sbom.read_bytes()
if hashlib.sha256(sbom_raw).hexdigest()!='3c4096f8c10905e4e00a91c7861713182c5a1e1953f5589fa1def35fb9b69e34':raise SystemExit('Pinned SBOM hash mismatch')
sbom=json.loads(sbom_raw);art={a['name']:(i,a) for i,a in enumerate(sbom['artifacts'])}
catalog={}
for i,f in enumerate(sbom['files']):catalog.setdefault(f['location']['path'],[]).append((i,f))
retrieval=json.loads(Path(__file__).with_name('archive-inputs.json').read_text())
targets={'coreutils':None,'coreutils-from-uutils':None,'gnu-coreutils':['/usr/bin/gnusort','/usr/bin/gnuuniq','/usr/bin/gnuid'],'rust-coreutils':['/usr/bin/coreutils']}
def sha(raw):return hashlib.sha256(raw).hexdigest()
def ar(raw):
 assert raw[:8]==b'!<arch>\n';offset=8;members={}
 while offset<len(raw):
  h=raw[offset:offset+60];assert len(h)==60 and h[58:60]==b'`\n';name=h[:16].decode('ascii').strip().rstrip('/');size=int(h[48:58]);assert 0<=size<=30000000 and offset+60+size<=len(raw) and name not in members
  members[name]=raw[offset+60:offset+60+size];offset+=60+size+(size%2)
 assert offset==len(raw) and members['debian-binary']==b'2.0\n';return members
def tar_members(raw):
 with tarfile.open(fileobj=io.BytesIO(raw),mode='r:*') as archive:
  members=archive.getmembers();assert len(members)<=10000 and sum(m.size for m in members)<=64000000
  for m in members:
   name=m.name[2:] if m.name.startswith('./') else m.name;p=PurePosixPath(name)
   assert not p.is_absolute() and '..' not in p.parts
   yield archive,m,'/'+str(p)
def control_fields(raw):
 fields={};current=None
 for line in raw.decode('utf-8').splitlines():
  if line.startswith((' ','\t')):
   assert current;fields[current]+='\n'+line
  elif not line:continue
  else:
   key,value=line.split(':',1);assert key not in fields;fields[key]=value.strip();current=key
 return fields
results=[]
for name,selected in targets.items():
 row=next(r for r in retrieval if r['package']==name);download=next(a for a in row['attempts'] if a.get('http_status')==200);raw=(folder/(name+'.deb')).read_bytes();assert sha(raw)==download['sha256']
 archive=ar(raw);control=next(v for k,v in archive.items() if k.startswith('control.tar.'));data=next(v for k,v in archive.items() if k.startswith('data.tar.'))
 fields=None;scripts=[]
 for tar,m,path in tar_members(control):
  if not m.isfile():continue
  content=tar.extractfile(m).read()
  if path=='/control':fields=control_fields(content)
  elif path.rsplit('/',1)[-1] in ['postinst','preinst','postrm','prerm']:
   scripts.append({'name':path,'sha256':sha(content),'size':len(content),'executed':False})
 assert fields is not None and fields['Package']==name
 i,a=art[name];assert fields['Version']==a['version'] and fields['Architecture']==a['metadata']['architecture']
 metadata={f['path']:f for f in a['metadata'].get('files',[])}
 selected=list(metadata) if selected is None else selected
 hashes=[];payload_paths=[]
 for tar,m,path in tar_members(data):
  if m.isfile():payload_paths.append(path)
  if path not in selected:continue
  assert m.isfile() and m.size<=20000000;payload=tar.extractfile(m).read();expected=metadata[path]['digest'];assert expected['algorithm']=='md5' and hashlib.md5(payload).hexdigest()==expected['value']
  observations=[]
  for index,file in catalog.get(path,[]):
   expected_sha=next(d['value'] for d in file['digests'] if d['algorithm']=='sha256');assert sha(payload)==expected_sha
   observations.append({'json_pointer':f'/files/{index}','sha256':expected_sha,'size':file['metadata']['size']});assert len(payload)==file['metadata']['size']
  assert observations
  hashes.append({'path':path,'size':len(payload),'sha256':sha(payload),'matches_retained_catalog_sha256':True,'package_md5_matches':True,'catalog_observations':observations})
 assert {r['path'] for r in hashes}==set(selected)
 results.append({'package':name,'version':a['version'],'source':fields.get('Source',name),'architecture':fields['Architecture'],'artifact_id':a['id'],'json_pointer':f'/artifacts/{i}',
  'control_selected_fields':{k:fields[k] for k in ['Package','Source','Version','Architecture','Pre-Depends','Depends','Provides','Essential','Protected'] if k in fields},
  'archive':download,'ar_member_sha256':{k:sha(v) for k,v in archive.items()},'regular_payload_file_count':len(payload_paths),'package_file_metadata_count':len(metadata),'selected_payload_matches':hashes,'maintainer_script_hashes':scripts,
  'scope':'Retained image catalog hash versus current HTTPS archive payload/control correlation only. No archive-key signature, configured APT candidate query, runtime resolution, binary version execution or source-to-binary rebuild proof.'})
out={'date':'2026-12-11','application_source':'b676f65654c2c2e881230622f9043b797e005767','experimental_image':'sha256:b19ba298aea256e395436a5a63499b505331468d5a2c4bebcb18c3b5af4ddfd4',
 'sbom_sha256':sha(sbom_raw),'packages':results,'selected_payload_hash_matches':sum(len(r['selected_payload_matches']) for r in results),
 'boundary':'All archive contents treated as data; no extraction by archive path, maintainer script/program execution, install, setpriv/useradd or UID/GID change. HTTPS/payload hashes are not authenticated InRelease/Packages/deb-signature or effective compiler/header provenance. Raw findings remain unchanged.'}
args.output.write_text(json.dumps(out,indent=2)+'\n',encoding='utf-8');print(json.dumps({'packages':len(results),'payload_hash_matches':out['selected_payload_hash_matches'],'programs_executed':0,'packages_installed':0}))
