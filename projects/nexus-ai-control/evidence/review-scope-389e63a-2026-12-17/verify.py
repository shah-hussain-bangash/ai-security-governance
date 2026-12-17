"""Read-only documentation assembly verification; no new application execution."""
from pathlib import Path
import argparse,hashlib,json,subprocess,sys
p=argparse.ArgumentParser();p.add_argument('--application-checkout',type=Path,required=True);x=p.parse_args();r=Path(__file__).resolve().parent;a=x.application_checkout.resolve();sha=lambda b:hashlib.sha256(b).hexdigest();m=json.loads((r/'manifest.json').read_bytes());assembly=json.loads((r/'assembly.json').read_bytes())
for n,h in m['files_sha256'].items():assert sha((r/n).read_bytes())==h,n
def git(*args):return subprocess.check_output(['git','-c','safe.directory='+a.as_posix(),*args],cwd=a)
assert assembly['application_source']==m['application_source']=='389e63ae15800f92ec19ced5c36a725ebc5514cb'
for name,h in assembly['application_files_sha256_lf'].items():
 assert sha(git('show',assembly['application_documentation_revision']+':'+name).replace(b'\r\n',b'\n'))==h
 assert sha((a/name).read_bytes().replace(b'\r\n',b'\n'))==h
q=subprocess.run([sys.executable,'-B',str(a/assembly['application_verifier'])],capture_output=True,text=True,encoding='utf-8');assert q.returncode==0,(q.stdout,q.stderr);out=json.loads(q.stdout);assert out==json.loads((r/'validation.json').read_bytes())
assert out['product_diff_paths']==1521 and out['non_documentation_or_evidence_paths']==90 and out['historical_bodies_preserved']==16 and out['gates_unaccepted']==14
print(json.dumps(dict(application_source=assembly['application_source'],application_documentation_revision=assembly['application_documentation_revision'],receipt_payload_hashes=len(m['files_sha256']),path_inventory_and_bodies_match=True,production_acceptance=False,scope='Static Git/document checks only.')))
