"""Owned Windows launcher worker-exit observation; no primary processes/state."""
import ctypes as c
from contextlib import closing
import json,os,socket,subprocess,sys,time
from pathlib import Path
import httpx,pytest
from sqlalchemy import select
from nexus.db import Action,Audit
from conftest import ctx,identifiers
from test_local_runtime import build_stub
from test_windows_local_shutdown import kernel,descendants,hold_owned,alive,process_identity

pytestmark=pytest.mark.skipif(os.name!='nt',reason='Native Windows owned-handle supervision observation')

@pytest.mark.parametrize('worker_exit_code',[0,23])
def test_owned_worker_exit_stops_local_api(ctx,tmp_path,worker_exit_code,record_testsuite_property):
 assert ctx['settings'].database_url.startswith('sqlite');frontend=build_stub(ctx);backend=Path(__import__('nexus').__file__).resolve().parent.parent
 with socket.socket() as reservation:reservation.bind(('127.0.0.1',0));port=reservation.getsockname()[1]
 origin='http://127.0.0.1:'+str(port);identity=tmp_path/'worker-identity.json';env={k:v for k,v in os.environ.items() if not k.startswith('NEXUS_')}
 for name in ctx['settings'].__dataclass_fields__:env['NEXUS_'+name.upper()]=str(getattr(ctx['settings'],name))
 env.update(NEXUS_FRONTEND_DIR=str(frontend.resolve()),NEXUS_ORIGIN='http://127.0.0.1:1')
 bootstrap=tmp_path/'observe_launcher.py';bootstrap.write_text('''import ctypes as c,json,os,sys
from ctypes import wintypes as w
from pathlib import Path
sys.path.insert(0,sys.argv[1])
from nexus import local
k=c.WinDLL('kernel32',use_last_error=True)
k.GetProcessTimes.argtypes=[w.HANDLE,*([c.POINTER(w.FILETIME)]*4)]
original=local.subprocess.Popen
def observe(args,*a,**kw):
    proc=original(args,*a,**kw)
    if isinstance(args,(list,tuple)) and list(args[1:])==['-m','nexus.worker']:
        created,exited,cpu_kernel,cpu_user=(w.FILETIME() for _ in range(4))
        assert k.GetProcessTimes(w.HANDLE(int(proc._handle)),c.byref(created),c.byref(exited),c.byref(cpu_kernel),c.byref(cpu_user))
        data={'pid':proc.pid,'parent_pid':os.getpid(),'created':(created.dwHighDateTime<<32)|created.dwLowDateTime,'module':'nexus.worker'}
        path=Path(sys.argv[3]);temporary=path.with_suffix('.tmp');temporary.write_text(json.dumps(data));os.replace(temporary,path)
    return proc
local.subprocess.Popen=observe
raise SystemExit(local.main(['--port',sys.argv[2]]))
''',encoding='utf-8')
 startup=subprocess.STARTUPINFO();startup.dwFlags|=subprocess.STARTF_USESHOWWINDOW;startup.wShowWindow=0;k=kernel();proc=None;handles=[];started=time.monotonic();log=tmp_path/'launcher.log'
 with log.open('w',encoding='utf-8') as output:
  try:
   proc=subprocess.Popen([sys.executable,'-I',str(bootstrap),str(backend),str(port),str(identity)],cwd=backend,env=env,stdin=subprocess.DEVNULL,stdout=output,stderr=output,creationflags=subprocess.CREATE_NEW_CONSOLE,startupinfo=startup)
   with httpx.Client(base_url=origin,trust_env=False,follow_redirects=False,timeout=2) as client:
    deadline=time.monotonic()+30
    while True:
     assert proc.poll() is None,'Owned launcher exited before readiness'
     try:
      if client.get('/health/ready').status_code==200:break
     except httpx.TransportError:pass
     assert time.monotonic()<deadline,'Owned API readiness deadline';time.sleep(.1)
    assert client.get('/v1/runtime').status_code==401
    login=client.post('/auth/local/login',headers={'Origin':origin},json={'email':'owner@nexus.local','password':'Test-Only-Password-123!'});assert login.status_code==200
    agent,tool=identifiers(ctx,name='Supplier Scout',kind='supplier');response=client.post('/v1/console/actions',headers={'Origin':origin,'X-CSRF-Token':login.json()['csrf'],'Idempotency-Key':'supervisor-exit-read-0001'},json={'agent_id':agent,'tool_id':tool,'request':{'action':'supplier:read','resource':'suppliers','arguments':{'supplier_id':'SUP-DEMO-104'}}});assert response.status_code==202;aid=response.json()['id'];deadline=time.monotonic()+30
    while True:
     row=client.get('/v1/actions/'+aid);assert row.status_code==200
     if row.json()['status']=='verified':break
     assert time.monotonic()<deadline,'Owned supplier verification deadline';time.sleep(.1)
   assert identity.exists() and ctx['connector'].count()==1;target=json.loads(identity.read_text());owned=descendants(k,proc.pid);assert target['module']=='nexus.worker' and target['pid'] in owned and target['parent_pid'] in owned and owned[target['pid']]==target['created'];handles=hold_owned(k,owned);worker=next(h for h in handles if k.GetProcessId(h)==target['pid']);assert alive(k,worker) and proc.poll() is None
   with ctx['db']() as db:
    saved=db.get(Action,aid);assert saved.status=='verified' and saved.attempts==1;before=[(e.id,e.event) for e in db.scalars(select(Audit).where(Audit.action_id==aid))]
   fault_at=time.monotonic();assert k.TerminateProcess(worker,worker_exit_code);launcher_exit=proc.wait(timeout=15);assert launcher_exit==1
   deadline=time.monotonic()+5
   while any(alive(k,h) for h in handles) and time.monotonic()<deadline:time.sleep(.1)
   survivors=[process_identity(k,h) for h in handles if alive(k,h)];assert not survivors
   worker_code=c.c_ulong();assert k.GetExitCodeProcess(worker,c.byref(worker_code)) and worker_code.value==worker_exit_code
   with socket.socket() as check:assert check.connect_ex(('127.0.0.1',port))!=0
   diagnostic='Execution worker stopped; shutting down the local API. Check the terminal error before restarting.';assert diagnostic in log.read_text(encoding='utf-8')
   with ctx['db']() as db:
    saved=db.get(Action,aid);assert saved.status=='verified' and saved.attempts==1;after=[(e.id,e.event) for e in db.scalars(select(Audit).where(Audit.action_id==aid))]
   assert set(before)==set(after) and ctx['connector'].count()==1;events=[e for _,e in after];assert events.count('execution.started')==events.count('execution.verified')==1
   record_testsuite_property('worker_exit.'+str(worker_exit_code),json.dumps({'injected_worker_exit_code':worker_exit_code,'observed_worker_exit_code':worker_code.value,'launcher_exit_code':launcher_exit,'owned_processes':[process_identity(k,h) for h in handles],'survivors':survivors,'port_closed':True,'worker_module_identity_recorded_before_fault':True,'supplier_status_preserved':'verified','supplier_attempts':1,'stored_mock_calls_before_after':1,'supplier_audit_ids_unchanged':True,'supplier_audit_events':events,'diagnostic_observed':True,'fault_to_observed_shutdown_seconds':round(time.monotonic()-fault_at,3),'total_case_seconds':round(time.monotonic()-started,3),'instrumentation':'Observation-only Popen wrapper inside isolated bootstrap delegates unchanged args/env/returned process and records worker PID/parent/creation time. Held handle, ancestry and creation time verified before TerminateProcess. No product source modification, fake polling or forced supervisor path.','scope':'Worker terminated only after verified supplier read. Stub frontend, not purchase/in-flight uncertainty, same-state restart, distributed heartbeat, representative RTO/SLO or production acceptance.'},sort_keys=True))
  finally:
   if proc is not None and proc.poll() is None and not handles:handles=hold_owned(k,descendants(k,proc.pid))
   for handle in reversed(handles):
    try:
     if alive(k,handle):assert k.TerminateProcess(handle,1)
    finally:k.CloseHandle(handle)
   if proc is not None and proc.poll() is None:proc.terminate();proc.wait(timeout=10)
   time.sleep(.2)
