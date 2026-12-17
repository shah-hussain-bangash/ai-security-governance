from pathlib import Path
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
