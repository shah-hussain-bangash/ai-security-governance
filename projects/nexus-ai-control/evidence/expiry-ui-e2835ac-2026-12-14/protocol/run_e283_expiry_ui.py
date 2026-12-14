from pathlib import Path
import hashlib,json,os,subprocess,time,datetime
r=Path(__file__).resolve().parents[1]; app=r/'outputs/nexus-procurement-candidate'; run=r/'work/expiry-ui-e283-20261214'; run.mkdir(exist_ok=False)
source='e2835acc22cedd68d0dd5addcfc11785fc08da57'; base='c154a7f0f333e600f565bb6b731ac7fded5d7b6e'
sha=lambda b:hashlib.sha256(b).hexdigest()
def git(*a):return subprocess.check_output(['git','-c','safe.directory='+app.as_posix(),*a],cwd=app).decode().strip()
assert git('rev-parse','HEAD')==base and not git('status','--porcelain')
trees={n:git('rev-parse',source+':'+n) for n in ['backend','frontend','scripts','.github/workflows','infra']}
assert all(git('rev-parse','HEAD:'+n)==v for n,v in trees.items())
receipt=json.loads((app/'docs/evidence/operator-warning-e2835ac-captures-2026-12-14/receipt.json').read_bytes())
assets={p.relative_to(app/'frontend/dist').as_posix():sha(p.read_bytes()) for p in (app/'frontend/dist').rglob('*') if p.is_file()}
assert assets==receipt['production_assets_sha256']
files={n:sha((app/n).read_bytes()) for n in ['backend/browser_tests/test_purchase_controls.py','backend/browser_tests/test_governed_purchase.py']}
env={k:v for k,v in os.environ.items() if not k.startswith('NEXUS_') and k not in ['PYTHONPATH','PYTHONHOME']}
env.update(PYTHONDONTWRITEBYTECODE='1',PYTHONUTF8='1',PYTHONIOENCODING='utf-8',PYTEST_DISABLE_PLUGIN_AUTOLOAD='1',PYTHONPATH=os.pathsep.join([str(app/'backend'),str(app/'backend/browser_tests')]),NEXUS_TEST_CHROMIUM='C:/Program Files/Google/Chrome/Application/chrome.exe',NEXUS_BROWSER_EVIDENCE_DIR=str(run/'captures'),OMP_NUM_THREADS='1',OPENBLAS_NUM_THREADS='1')
python='C:/Users/Gaming PC i9 3080/Documents/Codex/2026-11-18/gi/work/nexus-flagship-evidence-20261207/browser-venv/Scripts/python.exe'
t=time.monotonic(); started=datetime.datetime.now(datetime.timezone.utc).isoformat()
q=subprocess.run([python,'-B','-m','pytest','browser_tests/test_purchase_controls.py','-k','expired','-q','-p','no:cacheprovider','--basetemp='+str(run/'fixtures'),'--junitxml='+str(run/'verified.xml')],cwd=app/'backend',env=env,capture_output=True,text=True,encoding='utf-8',errors='replace',timeout=300)
(run/'run.log').write_bytes((q.stdout+q.stderr).encode())
assert not git('status','--porcelain') and files=={n:sha((app/n).read_bytes()) for n in files}
data=dict(application_source=source,source_tree=git('rev-parse',source+'^{tree}'),documentation_checkout=base,source_subtrees=trees,started_utc=started,runner_seconds=round(time.monotonic()-t,3),exit_code=q.returncode,test_files_sha256=files,production_assets_sha256=assets,scope='Four unchanged production-built UI expiry cases at 390/1440,light/dark. Fixture SQL expiry timestamp,owned natural OS worker restart before dispatch,synthetic MockBusiness; no naturally elapsed TTL,independent external receiver,real IdP,full accessibility or production acceptance. No product/build/dependency/image/model change.')
(run/'run.json').write_bytes((json.dumps(data,indent=2)+'\n').encode());print(q.stdout[-5000:]);print('exit_code',q.returncode);raise SystemExit(q.returncode)
