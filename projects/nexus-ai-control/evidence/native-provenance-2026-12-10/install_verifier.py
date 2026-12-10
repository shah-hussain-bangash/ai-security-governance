from pathlib import Path
import json,subprocess,sys
HERE=Path(__file__).resolve().parent;config=json.loads((HERE/'workspace.json').read_text(encoding='utf-8'));temp=Path(config['workspace']);venv=temp/'verify-env';assert not venv.exists()
subprocess.run([sys.executable,'-m','venv',str(venv)],check=True)
python=Path(config['verifier'])
command=[str(python),'-m','pip','--isolated','--disable-pip-version-check','install','--only-binary=:all:','--no-cache-dir','--index-url','https://pypi.org/simple','--report',str(HERE/'tool-install.json'),'pypi-attestations==0.0.32']
with (HERE/'tool-install.log').open('w',encoding='utf-8') as log:r=subprocess.run(command,stdout=log,stderr=subprocess.STDOUT,text=True)
print(json.dumps({'isolated_install_exit':r.returncode,'python':str(python)}));sys.exit(r.returncode)
