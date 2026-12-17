"""Fresh task-owned clone/setup; generated secrets stay private and in memory."""
from pathlib import Path
import datetime,hashlib,json,os,re,shutil,subprocess,time
import argparse
parser=argparse.ArgumentParser();parser.add_argument('--workspace',type=Path,required=True);args=parser.parse_args();root=args.workspace.resolve(strict=True);app=root/'outputs/nexus-procurement-candidate';task=root/'work/forced-surface-fresh-setup-7309990-20261217';assert task.exists() and not (task/'checkout').exists();fresh=task/'checkout';source='7309990cb39bea01586ea3fa5651871504814d56';sha=lambda b:hashlib.sha256(b).hexdigest()
assert shutil.disk_usage(root).free>8*1024**3,'Insufficient free space for bounded fresh setup'
env={k:v for k,v in os.environ.items() if not k.startswith(('NEXUS_','PIP_','NPM_CONFIG_','npm_config_')) and k not in ('PYTHONPATH','PYTHONHOME')}
for name in ['npm-user.rc','npm-global.rc']:(task/name).write_text('',encoding='utf-8')
env.update(PYTHONUTF8='1',PYTHONIOENCODING='utf-8',PIP_CONFIG_FILE=os.devnull,PIP_INDEX_URL='https://pypi.org/simple',PIP_CACHE_DIR=str(task/'pip-cache'),NPM_CONFIG_USERCONFIG=str(task/'npm-user.rc'),NPM_CONFIG_GLOBALCONFIG=str(task/'npm-global.rc'),NPM_CONFIG_CACHE=str(task/'npm-cache'),NPM_CONFIG_REGISTRY='https://registry.npmjs.org',NODE_OPTIONS='--max-old-space-size=1536')
stages=[]
def run(name,argv,cwd,timeout=600,input=None):
 start=time.monotonic();p=subprocess.run([str(v) for v in argv],cwd=cwd,env=env,input=input,capture_output=True,text=True,encoding='utf-8',errors='replace',timeout=timeout)
 stages.append({'name':name,'exit_code':p.returncode,'elapsed_seconds':round(time.monotonic()-start,3)})
 if p.returncode:
  (task/'failed-stages.json').write_bytes((json.dumps({'stages':stages,'failed_stage':name,'raw_output_withheld':True},indent=2)+'\n').encode())
  raise RuntimeError('Fresh setup stage failed: '+name+'; raw output withheld to protect generated credentials')
 print(json.dumps(stages[-1]),flush=True);return p.stdout
git=['git','-c','safe.directory='+app.as_posix(),'-c','core.longpaths=true']
run('local_source_clone',[*git,'clone','--no-local','--no-checkout',app,fresh],root,timeout=120)
fgit=['git','-c','safe.directory='+fresh.as_posix(),'-c','core.longpaths=true']
run('exact_source_checkout',[*fgit,'checkout','--detach',source],fresh,timeout=120)
assert subprocess.check_output([*fgit,'rev-parse','HEAD'],cwd=fresh,env=env,text=True).strip()==source
assert not subprocess.check_output([*fgit,'status','--porcelain'],cwd=fresh,env=env).strip()
assert not (fresh/'backend/.env').exists() and not (fresh/'backend/data').exists() and not (fresh/'.venv').exists()
run('fresh_python_environment',['C:/Python314/python.exe','-m','venv',fresh/'.venv'],fresh,timeout=120)
setup=run('documented_npm_setup',['powershell.exe','-NoProfile','-Command','npm.cmd run setup'],fresh,timeout=900)
match=re.search(r'Generated development password: ([A-Za-z0-9_-]+)',setup);assert match,'Fresh init did not generate expected private password'
setup_warnings={'large_build_chunk_warning': 'Some chunks are larger than' in setup, 'npm_deprecated_warning': 'deprecated' in setup.lower()};password=match.group(1);del setup,match
probe=r'''
import json,sys
from pathlib import Path
from fastapi.testclient import TestClient
from sqlalchemy import select
from nexus.app import create_app
from nexus.config import Settings
from nexus.db import Action,Audit,User,CURRENT_SCHEMA
from nexus.worker import run_once
password=json.loads(sys.stdin.read())['password'];root=Path.cwd().parent.resolve();settings=Settings.from_env();settings.validate()
assert settings.mode=='local' and settings.business_connector=='synthetic' and settings.live_inference==0
assert settings.database_url.startswith('sqlite:///') and Path(settings.database_url.removeprefix('sqlite:///')).resolve().is_relative_to(root)
assert Path(settings.mock_database).resolve().is_relative_to(root) and Path(settings.frontend_dir).resolve().is_relative_to(root)
app=create_app(settings)
def expect(response,status):
 assert response.status_code==status;return response.json()
def login(client,email):
 expect(client.post('/auth/local/login',json={'email':email,'password':password}),200)
 me=expect(client.get('/v1/me'),200);c=me['runtime_context']
 return {'X-CSRF-Token':me['csrf'],'X-Nexus-Environment':me['environment'],'X-Nexus-Context-ID':c['binding_id'],'X-Nexus-Context-Revision':str(c['revision'])}
try:
 with TestClient(app,base_url=settings.origin,headers={'Origin':settings.origin}) as owner:
  ready=expect(owner.get('/health/ready'),200);assert ready['schema_version']==CURRENT_SCHEMA==12
  assert owner.get('/v1/me').status_code==401
  home=owner.get('/');assert home.status_code==200 and 'text/html' in home.headers['content-type']
  assert owner.get('/nexus-governance.svg').headers['content-type'].startswith('image/svg+xml')
  h=login(owner,'owner@nexus.local');agents=expect(owner.get('/v1/agents'),200);tools=expect(owner.get('/v1/tools'),200)
  agent=next(a for a in agents if a['name']=='Procurement Atlas');tool=next(t for t in tools if t['kind']=='purchase')
  action=expect(owner.post('/v1/console/actions',headers={**h,'Idempotency-Key':'fresh-setup-purchase-0001'},json={'agent_id':agent['id'],'tool_id':tool['id'],'request':{'action':'purchase:create','resource':'purchase_requests','tool_version':tool['version'],'arguments':{'supplier_id':'SUP-DEMO-104','amount':'12500.00','currency':'USD','purpose':'Fresh setup synthetic purchase'}}}),202)
  assert action['status']=='awaiting_approval' and not run_once(app.state.factory,settings,app.state.connector) and app.state.connector.count()==0
  approval=expect(owner.get('/v1/approvals'),200)[0];body={'decision':'approve','expected_version':approval['version'],'request_hash':approval['payload_hash'],'comment':'Fresh disposable setup review'}
  assert owner.post('/v1/approvals/'+approval['id']+'/decision',json=body,headers=h).status_code==403
  with TestClient(app,base_url=settings.origin,headers={'Origin':settings.origin}) as reviewer:
   rh=login(reviewer,'reviewer@nexus.local');expect(reviewer.post('/v1/approvals/'+approval['id']+'/decision',json=body,headers=rh),200)
  assert app.state.connector.count()==0 and run_once(app.state.factory,settings,app.state.connector)
  row=expect(owner.get('/v1/actions/'+action['id']),200);assert row['status']=='verified' and row['attempts']==1 and app.state.connector.count()==1
  with app.state.factory() as db:
   events=list(db.scalars(select(Audit.event).where(Audit.action_id==action['id'])));users=list(db.scalars(select(User.id)))
   for name in ['policy.require_approval','approval.required','approval.approved','execution.started','execution.verified']:assert events.count(name)==1
   assert len(users)==3
  print(json.dumps({'passed':True,'schema':12,'local_users':3,'anonymous_denied':True,'production_index_and_svg_served':True,'self_approval_denied':True,'independent_review':True,'stored_mock_dispatch_calls':1,'effect_measurement_scope':'One built-in MockBusiness calls-ledger row plus verified action/audit. No independent receiver purchase table directly asserted in this setup smoke.','dispatch_attempts':1,'audit_events':events,'worker_scope':'in-process run_once, not OS-process restart or live customer dispatch','live_model_calls':0}))
finally:app.state.engine.dispose()
'''
venv=fresh/'.venv/Scripts/python.exe';probe_output=run('fresh_environment_api_governance_smoke',[venv,'-c',probe],fresh/'backend',timeout=120,input=json.dumps({'password':password}));del password
smoke=json.loads(probe_output.strip().splitlines()[-1]);assert smoke['passed']
freeze=run('installed_runtime_versions',[venv,'-m','pip','freeze','--all'],fresh,timeout=60).splitlines()
dist=fresh/'frontend/dist';assert (dist/'index.html').exists();assets={p.relative_to(dist).as_posix():sha(p.read_bytes()) for p in dist.rglob('*') if p.is_file()}
report={'date':'2026-12-17','checked_at_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'application_source':source,'source_tree':subprocess.check_output([*fgit,'rev-parse','HEAD^{tree}'],cwd=fresh,env=env,text=True).strip(),'source_copy':'Fresh local clone --no-local/--no-checkout from existing repository, detached exact commit. No operator .env, databases, dependencies or untracked files copied. Not a fresh GitHub network download.','setup_warnings':setup_warnings,'stages':stages,'python':run('python_version',[venv,'--version'],fresh,timeout=30).strip(),'node':run('node_version',['node','--version'],fresh,timeout=30).strip(),'installed_distributions':freeze,'requirements_sha256':sha((fresh/'backend/requirements.txt').read_bytes().replace(b'\r\n',b'\n')),'frontend_lock_sha256':sha((fresh/'frontend/package-lock.json').read_bytes().replace(b'\r\n',b'\n')),'production_assets_sha256':assets,'smoke':smoke,'private_state':'New task-owned .env, local databases and generated development credentials remain private in the disposable checkout. No secret values or setup stdout published. No existing environment/account/settings/service changed.','process_config':'NEXUS variables/PYTHONPATH removed only from child environment; task-owned pip/npm configs/caches and public registries. Existing user credentials/configs not used for package installation.','scope':'Fresh local Windows Python/Node dependency install, production build and schema-12 init, plus in-process synthetic governance smoke. No OS-worker restart here, backup/restore/customer/provider/network acceptance or production readiness; separate browser/CI results retain their scopes.'}
(task/'report.json').write_text(json.dumps(report,indent=2)+'\n',encoding='utf-8');print(json.dumps({'passed':True,'source':source,'stages':len(stages),'schema':12,'stored_mock_dispatch_calls':1,'secrets_published':False}),flush=True)
