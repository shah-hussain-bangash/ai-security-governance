"""Offline static source/report audit only; no network,tests or purchase execution."""
from pathlib import Path
import argparse,hashlib,json,subprocess,xml.etree.ElementTree as E
q=argparse.ArgumentParser();q.add_argument('--packet',required=True);q.add_argument('--application',required=True);q.add_argument('--security',required=True);a=q.parse_args();p=Path(a.packet).resolve();app=Path(a.application).resolve();sec=Path(a.security).resolve();sha=lambda b:hashlib.sha256(b).hexdigest()
def git(d,*args):return subprocess.check_output(['git','-c','safe.directory='+d.as_posix(),'-c','core.longpaths=true',*args],cwd=d)
m=json.loads((p/'manifest.json').read_bytes());r=json.loads((p/'review.json').read_bytes());assert len(m['files_sha256'])==5 and r['application_source']==m['application_source']=='6a9e50b14fcffe078f38d75bd3813ed90d6a4b44'
for n,h in m['files_sha256'].items():
 f=(p/n).resolve();assert f.parent==p and sha(f.read_bytes())==h,n
source=r['application_source'];assert git(app,'rev-parse',source+'^{tree}').decode().strip()==r['source_tree']
for n,h in r['source_files_sha256'].items():assert sha(git(app,'show',source+':'+n))==h and (app/n).read_bytes().replace(b'\r\n',b'\n')==git(app,'show',source+':'+n).replace(b'\r\n',b'\n'),n
for n,h in r['product_subtrees'].items():assert git(app,'rev-parse','HEAD:'+n).decode().strip()==h==git(app,'rev-parse',source+':'+n).decode().strip(),n
assert sha((p/'source-review.cjs').read_bytes())==r['helper_sha256'];facts=json.loads(subprocess.check_output(['node',str(p/'source-review.cjs'),str(app)]));assert facts==r['inspection']
b=r['existing_report_binding'];raw=git(sec,'show',b['security_revision']+':'+b['path']);assert sha(raw)==b['sha256'];cases=[]
for c in E.fromstring(raw).iter('testcase'):
 if any(n in c.get('name','') for n in ['test_full_request_history_search_paging_and_recovery','test_operator_recovers_original_uncertain_purchase']):cases.append(dict(name=c.get('name'),classname=c.get('classname'),passed=all(c.find(k) is None for k in ['failure','error','skipped'])))
assert cases==b['passed_cases'] and len(cases)==5 and all(c['passed'] for c in cases)
c=r['existing_ci_binding'];raw=git(sec,'show',c['security_revision']+':'+c['path']);assert sha(raw)==c['sha256'];ci=json.loads(raw);assert ci['source']==source and ci['tree']==r['source_tree'] and ci['actual_checkout']==c['actual_checkout']
assert r['new_runtime_tests']==0 and r['production_acceptance'] is False and r['image_adoption']=={'default':'HOLD','experimental':'HOLD'} and r['risk_acceptance'] is None and r['independent_bilingual_review']=='PENDING_BY_USER_DECISION'
print(json.dumps(dict(audit='PASSED',application_source=source,packet_hashes=5,source_files_bound=5,existing_report_cases_bound=5,new_runtime_tests=0,scope='Static AST/source/hash and retained report consistency,not new dynamic polling/UI tests or qualified security/accessibility/production acceptance.')))
