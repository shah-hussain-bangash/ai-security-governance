from pathlib import Path
import datetime,hashlib,json,os,subprocess,zipfile
r=Path(__file__).resolve().parents[1];task=r/'work/native-wheel-provenance-7309990-20261217';plan=json.loads((task/'protocol.json').read_bytes());sha=lambda x:hashlib.sha256(x).hexdigest();venv=task/'verifier-env';python=venv/'Scripts/python.exe';artifact=task/'artifacts'/plan['selected_filename'];assert sha(artifact.read_bytes())==plan['selected_sha256'];mutdir=task/'tampered-v2';mutdir.mkdir(exist_ok=False);tampered=mutdir/plan['selected_filename'];tampered.write_bytes(artifact.read_bytes()+b'\n')
bootstrap=r'''from pathlib import Path
import json,os,runpy,socket,sys,tempfile
task=Path(sys.argv[1]).resolve();case=sys.argv[2];assert Path(sys.prefix).resolve()==task/'verifier-env';root=task/'verification-state-v2'/case;root.mkdir(parents=True);temp=root/'temp';temp.mkdir();tempfile.tempdir=str(temp);writes=[]
def confined(path):
 if isinstance(path,int):return
 target=Path(os.fsdecode(path)).resolve()
 if not target.is_relative_to(task):raise RuntimeError('Verifier attempted a write outside task state')
 writes.append(target.relative_to(task).as_posix())
def audit(event,args):
 if event=='open':
  path,mode,flags=args
  if (isinstance(mode,str) and any(x in mode for x in 'wax+')) or isinstance(flags,int) and flags&(os.O_WRONLY|os.O_RDWR|os.O_CREAT|os.O_TRUNC|os.O_APPEND):confined(path)
 elif event in ('os.mkdir','os.remove','os.rmdir','os.chmod'):confined(args[0])
 elif event in ('os.rename','os.replace'):
  confined(args[0]);confined(args[1])
sys.addaudithook(audit)
# Block outbound connection/DNS events without changing the socket class.
def network_audit(event,args):
 if event in ('socket.connect','socket.getaddrinfo','socket.sendto','socket.sendmsg'):raise RuntimeError('Outbound network forbidden during offline attestation verification')
sys.addaudithook(network_audit)
import platformdirs
platformdirs.user_cache_dir=lambda *a,**k:str(root/'cache')
platformdirs.user_data_dir=lambda *a,**k:str(root/'data')
sys.argv=['pypi-attestations',*sys.argv[3:]]
try:runpy.run_module('pypi_attestations',run_name='__main__')
finally:(root/'python-write-paths.json').write_text(json.dumps(sorted(set(writes)),indent=2)+'\n')
''';(task/'offline-bootstrap-v2.py').write_bytes(bootstrap.encode());(task/'execution-freeze-v2.json').write_bytes((json.dumps({'prepared_at_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'protocol_sha256':sha((task/'protocol.json').read_bytes()),'bootstrap_sha256':sha(bootstrap.encode()),'original_sha256':sha(artifact.read_bytes()),'tampered_sha256':sha(tampered.read_bytes()),'tamper':'Append exactly one LF byte, preserving the same wheel filename in a separate directory.','directory_routing_only':True,'network_forbidden_during_verification':True,'frozen_before_verifier_execution':True},indent=2)+'\n').encode())
env={k:v for k,v in os.environ.items() if not k.startswith(('NEXUS_','PIP_','NPM_CONFIG_','npm_config_')) and k not in ['PYTHONPATH','PYTHONHOME','GH_TOKEN','GITHUB_TOKEN','AWS_ACCESS_KEY_ID','AWS_SECRET_ACCESS_KEY','AWS_SESSION_TOKEN']};env.update(PYTHONDONTWRITEBYTECODE='1',PYTHONUTF8='1',PYTHONIOENCODING='utf-8');cases=[]
for name,repo,file,expected in [('original',plan['expected_repository'],artifact,0),('wrong-repository',plan['wrong_repository_control'],artifact,1),('changed-wheel',plan['expected_repository'],tampered,1)]:
 cmd=[str(python),'-I','-B',str(task/'offline-bootstrap-v2.py'),str(task),name,'verify','pypi','--offline','--repository',repo,'--provenance-file',str(task/'provenance.json'),str(file)];start=datetime.datetime.now(datetime.timezone.utc).isoformat();p=subprocess.run(cmd,cwd=task,env=env,capture_output=True,text=True,encoding='utf-8',errors='replace',timeout=60);log=p.stdout+p.stderr;(task/(name+'-v2.log')).write_bytes(log.encode());cases.append({'name':name,'expected_exit_code':expected,'actual_exit_code':p.returncode,'expectation_met':p.returncode==expected and ('Traceback' not in log) and (name=='original' or 'Verification failed' in log),'started_at_utc':start,'ended_at_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'artifact_sha256':sha(file.read_bytes()),'repository_policy':repo,'log_sha256':sha(log.encode()),'log_file':name+'-v2.log'})
versions=json.loads(subprocess.check_output([str(python),'-I','-B','-c',"import json,platform,importlib.metadata as m;print(json.dumps({'python':platform.python_version(),'distributions':{d.metadata['Name']:d.version for d in m.distributions()}}))"],env=env,cwd=task));(task/'verifier-environment.json').write_bytes((json.dumps(versions,indent=2)+'\n').encode());embedded={}
with zipfile.ZipFile(next(task.glob('sigstore-*.whl'))) as z:
 for n in z.namelist():
  if n.endswith('trusted_root.json'):
   raw=z.read(n);embedded[n]={'sha256':sha(raw),'bytes':len(raw)}
roots=[]
for p in (task/'verification-state-v2').rglob('trusted_root.json'):
 h=sha(p.read_bytes());matches=[n for n,v in embedded.items() if v['sha256']==h];assert matches;roots.append({'file':p.relative_to(task).as_posix(),'sha256':h,'matches_embedded_sigstore_files':matches})
out={'application_source':plan['application_source'],'checked_at_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'selected_filename':plan['selected_filename'],'selected_sha256':plan['selected_sha256'],'cases':cases,'checks_completed':3,'unexpected_failures':sum(not c['expectation_met'] for c in cases),'expected_rejections':sum(c['expectation_met'] and c['expected_exit_code']!=0 for c in cases),'embedded_sigstore_roots':embedded,'loaded_root_receipts':roots,'tool_versions':{'pypi-attestations':versions['distributions']['pypi-attestations'],'sigstore':versions['distributions']['sigstore']},'target_runtime_installed_artifact_binding':False,'native_build_provenance_accepted':False,'production_acceptance':False,'scope':'Official CLI in isolated tool venv,offline with bundled production roots and socket guard;only platformdirs cache/data paths redirected and Python writes confined. Signature/identity/digest verification code unchanged. No fresh TUF update,independent trust-root/tool review,installed application-wheel binding,compiler/header/OpenSSL/SLSA build attestation or security acceptance.'};(task/'verification-v2.json').write_bytes((json.dumps(out,indent=2)+'\n').encode());print(json.dumps({'cases':cases,'loaded_roots':len(roots),'unexpected_failures':out['unexpected_failures']}))
