from pathlib import Path
import datetime,hashlib,json,os,shutil,subprocess,time
HERE=Path(__file__).resolve().parent;config=json.loads((HERE/'workspace.json').read_text(encoding='utf-8'));temp=Path(config['workspace']);python=config['verifier']
comparison=json.loads((HERE/'wheel-comparison.json').read_text(encoding='utf-8'))
env=os.environ.copy();env.update(PYTHONUTF8='1',PYTHONIOENCODING='utf-8',NO_COLOR='1',XDG_CACHE_HOME=str(temp/'cache'),LOCALAPPDATA=str(temp/'user-cache'))
env.update(WIN_PD_OVERRIDE_LOCAL_APPDATA=str(temp/'user-cache'),WIN_PD_OVERRIDE_APPDATA=str(temp/'user-data'))
resolved=subprocess.check_output([python,'-c',"import json,platformdirs; print(json.dumps([platformdirs.user_data_dir('sigstore-python','sigstore'),platformdirs.user_cache_dir('sigstore-python','sigstore')]))"],text=True,encoding='utf-8',env=env)
assert all(Path(p).is_relative_to(temp) for p in json.loads(resolved))
(HERE/'resolved-verifier-cache.json').write_text(resolved,encoding='utf-8')
def run(name,mode,repository,provenance,wheel):
 args=[python,'-m','pypi_attestations','verify','pypi','--repository',repository,'--provenance-file',str(provenance),str(wheel)]
 start=time.monotonic();r=subprocess.run(args,text=True,encoding='utf-8',errors='replace',capture_output=True,env=env,timeout=90)
 text=r.stdout+r.stderr;path=HERE/f'{name}-{mode}.log';path.write_text(text,encoding='utf-8')
 return {'mode':mode,'exit_code':r.returncode,'elapsed_seconds':round(time.monotonic()-start,3),'expected_repository':repository,'log':path.name,'raw_log_sha256':hashlib.sha256(path.read_bytes()).hexdigest(),'artifact_sha256':hashlib.sha256(wheel.read_bytes()).hexdigest(),'provenance_sha256':hashlib.sha256(provenance.read_bytes()).hexdigest()}
out=[]
for p in comparison['packages']:
 name=p['package'];wheel=Path(p['wheel_path']);provenance=HERE/(name+'-provenance.json')
 row={'package':name,'version':p['version'],'native_file_count':len(p['native_files']),'provenance_http_status':p['provenance_http_status'],'expected_repository':p['expected_repository'],'runs':[]}
 if p['provenance_http_status']!=200:
  row['status']='not_verified_missing_provenance';out.append(row);print(json.dumps({'package':name,'status':row['status']}),flush=True);continue
 # Publisher policies were selected before parsing the attestation, not adapted to make it pass.
 if name!='numpy':assert any(url.rstrip('/')==p['expected_repository'] for url in (p['project_urls'] or {}).values())
 valid=run(name,'valid',p['expected_repository'],provenance,wheel);row['runs'].append(valid)
 if valid['exit_code']!=0:
  row['status']='verification_failed';out.append(row);print(json.dumps({'package':name,'status':row['status'],'exit':valid['exit_code']}),flush=True);continue
 wrong=run(name,'wrong-publisher','https://github.com/nexus-negative-control/not-the-publisher',provenance,wheel);row['runs'].append(wrong)
 folder=temp/'tampered'/name;folder.mkdir(parents=True,exist_ok=False);tampered=folder/wheel.name;shutil.copyfile(wheel,tampered)
 with tampered.open('ab') as f:f.write(b'\0')
 assert hashlib.sha256(tampered.read_bytes()).hexdigest()!=p['wheel_sha256']
 row['runs'].append(run(name,'changed-artifact',p['expected_repository'],provenance,tampered))
 row['status']='valid_verified_controls_pending_log_review';out.append(row);print(json.dumps({'package':name,'exit_codes':[r['exit_code'] for r in row['runs']]}),flush=True)
tool=subprocess.check_output([python,'-m','pip','freeze','--all'],text=True,encoding='utf-8');(HERE/'verifier-packages.txt').write_text(tool,encoding='utf-8')
report={'checked_at_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'tool':'pypi-attestations==0.0.32','packages':out,'security_settings':'Default production verification and online TUF refresh. No staging/offline/custom trust root; only cache paths redirected to the task workspace. Inspected Linux wheels are data, never imported or executed.','scope':'Publish attestations bind artifact subject and expected publisher repository; not complete compiler/header inputs, source security review or organization acceptance.'}
(HERE/'publisher-verification.json').write_text(json.dumps(report,indent=2)+'\n',encoding='utf-8')
