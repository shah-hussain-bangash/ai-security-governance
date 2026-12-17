"""Execute exact documented recipe in a hidden owned console; raw output stays in memory."""
from pathlib import Path
import datetime,hashlib,json,os,queue,re,socket,subprocess,sys,threading,time
import httpx
ROOT=Path(__file__).resolve().parents[1];APP=ROOT/'outputs/nexus-procurement-candidate';RUN=ROOT/'work/network-recipe-7309990-20261217-run';RUN.mkdir(exist_ok=False)
sys.path.insert(0,str(APP/'backend'));sys.path.insert(0,str(APP/'backend/tests'))
from test_windows_local_shutdown import kernel,descendants,hold_owned,alive,process_identity,send_owned_ctrl_c
sha=lambda b:hashlib.sha256(b).hexdigest()
source='7309990cb39bea01586ea3fa5651871504814d56';guide=(APP/'docs/LOCAL_PILOT_ACCEPTANCE.md').read_text();recipe=(ROOT/'work/portfolio-demo-setup-example.ps1').read_bytes();canonical=recipe.replace(b'\r\n',b'\n');assert canonical.decode().strip() in guide
(RUN/'recipe.ps1').write_bytes(recipe)
protocol={'application_source':source,'documentation_checkout':'3cbc0b8549c956b76e908091826565644049f277','prepared_at_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'recipe_sha256_lf':sha(canonical),'driver_sha256':sha(Path(__file__).read_bytes()),'git_remote':'https://github.com/shah-hussain-bangash/nexus-ai-control.git','bounds_seconds':{'setup':600,'ready':30,'stop':20},'scope':'Exact original guarded PowerShell recipe, fresh GitHub network clone, new venv/public registries/cache and default disposable SQLite. Generated credentials/raw output held in memory only. Real hidden console and held ancestry/creation-time handles; no primary service/global config changes. No new browser/model/image/capacity/production acceptance.'}
(RUN/'protocol.json').write_text(json.dumps(protocol,indent=2)+'\n')
env=os.environ.copy();env.update(PYTHONDONTWRITEBYTECODE='1',PYTHONUTF8='1',PYTHONIOENCODING='utf-8',GIT_TERMINAL_PROMPT='0',GIT_OPTIONAL_LOCKS='0')
startup=subprocess.STARTUPINFO();startup.dwFlags|=subprocess.STARTF_USESHOWWINDOW;startup.wShowWindow=0
proc=None;handles=[];k=kernel();events=[];secret=None;origin=None;warnings=[];lines=queue.Queue();started=time.monotonic();success=False;report={}
def git(*args):return subprocess.check_output(['git','-c','safe.directory='+clone.as_posix(),'-c','core.longpaths=true',*args],cwd=clone).decode().strip()
def event(stage):
 if not any(x['stage']==stage for x in events):events.append({'stage':stage,'elapsed_seconds':round(time.monotonic()-started,3)});print(json.dumps(events[-1]),flush=True)
def consume():
 global secret,origin
 for raw in iter(proc.stdout.readline,b''):
  line=raw.decode('utf-8',errors='replace').strip()
  if 'Generated development password: ' in line:secret=line.split('Generated development password: ',1)[1].strip()
  match=re.search(r'Starting NEXUS at: (http://127\.0\.0\.1:\d+)',line)
  if match:origin=match.group(1)
  for fragment,stage in [('Cloning into','network-clone-started'),('HEAD is now at 7309990','pinned-checkout'),('Successfully installed','runtime-dependencies-installed'),('added ','npm-install-output'),('built in','production-build-output'),('Local synthetic workspace initialized.','new-schema-initialized'),('Setup complete.','setup-complete'),('Starting NEXUS at:','launcher-started')]:
   if fragment in line:lines.put(stage)
  if re.search(r'warn(?:ing)?',line,re.I) and 'password' not in line.lower():
   warnings.append(line.replace(str(RUN),'DISPOSABLE_ROOT').replace(RUN.as_posix(),'DISPOSABLE_ROOT')[:700])
 proc.stdout.close()
try:
 proc=subprocess.Popen(['powershell.exe','-NoProfile','-ExecutionPolicy','Bypass','-File',str(RUN/'recipe.ps1')],cwd=RUN,env=env,stdin=subprocess.DEVNULL,stdout=subprocess.PIPE,stderr=subprocess.STDOUT,creationflags=subprocess.CREATE_NEW_CONSOLE,startupinfo=startup)
 reader=threading.Thread(target=consume,daemon=True);reader.start()
 while not origin:
  try:event(lines.get(timeout=.5))
  except queue.Empty:pass
  assert proc.poll() is None,'Recipe exited before launcher announcement'
  assert time.monotonic()-started<600,'Bounded recipe setup timeout'
 event('launcher-announcement-observed');assert secret,'Generated credential not observed in memory'
 clone=RUN/'nexus-procurement-demo-7309990';assert git('rev-parse','HEAD')==source and git('remote','get-url','origin')==protocol['git_remote']
 assert git('status','--porcelain')=='' and (clone/'.venv/Scripts/python.exe').is_file()
 ready=time.monotonic()
 with httpx.Client(base_url=origin,headers={'Origin':origin},trust_env=False,timeout=3) as owner,httpx.Client(base_url=origin,headers={'Origin':origin},trust_env=False,timeout=3) as reviewer:
  while True:
   try:
    response=owner.get('/health/ready')
    if response.status_code==200:assert response.json()['schema_version']==12;break
   except httpx.TransportError:pass
   assert proc.poll() is None and time.monotonic()-ready<30;time.sleep(.1)
  event('schema-12-ready');assert owner.get('/v1/me').status_code==401
  assert owner.get('/').status_code==200
  def login(client,email):
   assert client.post('/auth/local/login',json={'email':email,'password':secret}).status_code==200
   me=client.get('/v1/me').json();ctx=me['runtime_context'];return {'X-CSRF-Token':me['csrf'],'X-Nexus-Environment':me['environment'],'X-Nexus-Context-ID':ctx['binding_id'],'X-Nexus-Context-Revision':str(ctx['revision'])}
  oh=login(owner,'owner@nexus.local');rh=login(reviewer,'reviewer@nexus.local');agents=owner.get('/v1/agents').json();tools=owner.get('/v1/tools').json();agent=next(x for x in agents if x['name']=='Procurement Atlas');tool=next(x for x in tools if x['kind']=='purchase')
  args={'supplier_id':'SUP-DEMO-104','amount':'12500.00','currency':'USD','purpose':'Synthetic fresh GitHub recipe acceptance smoke'}
  response=owner.post('/v1/console/actions',headers={**oh,'Idempotency-Key':'network-recipe-purchase-0001'},json={'agent_id':agent['id'],'tool_id':tool['id'],'request':{'action':'purchase:create','resource':'purchase_requests','tool_version':tool['version'],'arguments':args}});assert response.status_code==202 and response.json()['status']=='awaiting_approval';aid=response.json()['id']
  approval=next(x for x in owner.get('/v1/approvals').json() if x['action_id']==aid)
  decision={'decision':'approve','expected_version':approval['version'],'request_hash':approval['payload_hash'],'comment':'Independent synthetic fresh recipe review'}
  assert owner.post('/v1/approvals/'+approval['id']+'/decision',headers=oh,json=decision).status_code==403
  assert reviewer.post('/v1/approvals/'+approval['id']+'/decision',headers=rh,json=decision).status_code==200
  deadline=time.monotonic()+25
  while True:
   action=owner.get('/v1/actions/'+aid).json()
   if action['status']=='verified':break
   assert time.monotonic()<deadline;time.sleep(.2)
  assert action['attempts']==1;event('independently-approved-purchase-verified')
 import sqlite3
 with sqlite3.connect(clone/'backend/data/mock_business.db') as business:
  assert business.execute('SELECT count(*) FROM calls WHERE intent=?',(aid,)).fetchone()[0]==1
  payload=json.loads(business.execute('SELECT payload FROM results WHERE intent=?',(aid,)).fetchone()[0]);assert all(payload[x]==v for x,v in args.items()) and payload['state']=='created'
 with sqlite3.connect(clone/'backend/data/nexus.db') as db:
  audit=[x[0] for x in db.execute('SELECT event FROM audit_events WHERE action_id=?',(aid,))]
  assert all(audit.count(x)==1 for x in ['approval.approved','execution.started','execution.verified'])
 handles=hold_owned(k,descendants(k,proc.pid));identities=[process_identity(k,h) for h in handles];assert handles
 signal=RUN/'signal';signal.mkdir();send_owned_ctrl_c(proc.pid,{k.GetProcessId(h) for h in handles},signal);code=proc.wait(timeout=20);reader.join(timeout=5)
 deadline=time.monotonic()+5
 while any(alive(k,h) for h in handles) and time.monotonic()<deadline:time.sleep(.1)
 assert not any(alive(k,h) for h in handles)
 port=int(origin.rsplit(':',1)[1])
 with socket.socket() as check:assert check.connect_ex(('127.0.0.1',port))!=0
 event('owned-console-stopped-port-closed')
 assets={p.relative_to(clone/'frontend/dist').as_posix():sha(p.read_bytes()) for p in sorted((clone/'frontend/dist').rglob('*')) if p.is_file()}
 report.update(purchase={'status':'verified','attempts':1,'stored_result_rows':1,'stored_call_rows':1,'self_approval_denied':True,'independent_approval':True,'exact_arguments_verified':True,'audit_events':audit},owned_processes=identities,console_exit_code=code,owned_survivors=0,port_closed=True,production_assets_sha256=assets,tracked_source_clean=git('status','--porcelain')=='',fresh_clone_head=git('rev-parse','HEAD'))
 success=True
except BaseException as error:
 report['failure_type']=type(error).__name__;report['failure_message']=str(error) if isinstance(error,AssertionError) else 'See bounded driver stage classification; raw output not retained.'
finally:
 if proc is not None and proc.poll() is None:
  if not handles:handles=hold_owned(k,descendants(k,proc.pid))
  for h in reversed(handles):
   if alive(k,h):k.TerminateProcess(h,1)
  proc.wait(timeout=10)
 for h in handles:k.CloseHandle(h)
 secret=None
 report.update(application_source=source,passed=success,events=events,warnings=warnings,raw_setup_output_retained=False,credential_published=False,elapsed_seconds=round(time.monotonic()-started,3),ended_at_utc=datetime.datetime.now(datetime.timezone.utc).isoformat(),protocol_sha256=sha((RUN/'protocol.json').read_bytes()),production_acceptance=False)
 (RUN/'run.json').write_text(json.dumps(report,indent=2)+'\n');print(json.dumps({'passed':success,'failure_type':report.get('failure_type'),'elapsed_seconds':report['elapsed_seconds'],'last_stage':events[-1] if events else None}),flush=True)
raise SystemExit(0 if success else 1)
