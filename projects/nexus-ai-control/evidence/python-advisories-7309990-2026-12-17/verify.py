"""Offline API response/input/source consistency only. No network/application execution."""
from pathlib import Path
import argparse,hashlib,json,re,subprocess,sys
if sys.flags.optimize:raise SystemExit('Run without -O')
p=argparse.ArgumentParser();p.add_argument('--security',type=Path);p.add_argument('--application',type=Path);args=p.parse_args();r=Path(__file__).resolve().parent;sha=lambda x:hashlib.sha256(x).hexdigest();normal=lambda x:re.sub(r'[-_.]+','-',x).lower();data=lambda n:json.loads((r/n).read_bytes());m=data('manifest.json')
for n,h in m['files_sha256'].items():
 q=(r/n).resolve();assert q.is_relative_to(r) and not q.is_symlink() and sha(q.read_bytes())==h,n
s=data('summary.json');i=data('input.json');report=data('source-setup-report.json');binding=data('source-binding.json');assert s['application_source']==i['application_source']==report['application_source']==binding['application_source']==m['application_source']=='7309990cb39bea01586ea3fa5651871504814d56' and s['status']=='COMPLETE' and s['input_sha256']==sha((r/'input.json').read_bytes())
assert i['source_report_sha256']==sha((r/'source-setup-report.json').read_bytes()) and i['requirements_sha256_lf']==report['requirements_sha256']==sha((r/'requirements.txt').read_bytes()) and i['protocol_frozen_before_network'] and i['query_count']==31
installed=i['coordinates'];assert len(installed)==30 and len({x['name'] for x in installed})==30 and [x['installed_name_version'] for x in installed]==report['installed_distributions'] and all(x['installed'] for x in installed)
direct={}
for line in (r/'requirements.txt').read_text().splitlines():
 match=re.fullmatch(r'([A-Za-z0-9._-]+)(?:\[[^\]]+\])?==([^\s;]+)',line);assert match;direct[normal(match[1])]=match[2]
assert len(direct)==10 and sum(x['role']=='direct' for x in installed)==10 and sum(x['role']=='transitive' for x in installed)==19 and sum(x['role']=='installer' for x in installed)==1
for x in installed:
 name,version=x['installed_name_version'].split('==');assert normal(name)==x['name'] and version==x['version'] and x['role']==('direct' if x['name'] in direct else 'installer' if x['name']=='pip' else 'transitive')
 if x['role']=='direct':assert direct[x['name']]==x['version']
control=i['separate_positive_control'];assert control['name']=='pip' and control['version']=='25.0.1' and not control['installed'];allinputs=installed+[control];query=data('batch-0-request.json');response=data('batch-0-response.json');assert len(response['results'])==31 and query=={'queries':[{'package':{'ecosystem':'PyPI','name':x['name']},'version':x['version']} for x in allinputs]}
assert all(not x.get('next_page_token') and 'error' not in x for x in response['results'])
details={}
for rec in s['receipts']:
 assert rec['status']=='received' and rec['http_status']==200;raw=(r/(rec['label']+'-response.json')).read_bytes();assert sha(raw)==rec['response_sha256'] and len(raw)==rec['response_bytes']
 if rec['method']=='POST':assert sha((r/(rec['label']+'-request.json')).read_bytes())==rec['request_sha256'] and rec['label']=='batch-0'
 else:
  v=json.loads(raw);assert rec['url']=='https://api.osv.dev/v1/vulns/'+v['id'];details[v['id']]=v
assert len(s['rows'])==31
for coordinate,row,result in zip(allinputs,s['rows'],response['results']):
 for k,v in coordinate.items():assert row[k]==v
 ids=sorted(x['id'] for x in result.get('vulns',[]));assert row['osv_ids']==ids and row['advisory_aliases']=={x:details[x].get('aliases',[]) for x in ids}
assert all(not x['osv_ids'] for x in s['rows'][:-1]) and s['installed_coordinates_with_matches']==s['installed_match_records']==0 and s['installed_unique_ids']==[]
controlids=set(s['rows'][-1]['osv_ids'])|{x for xs in s['rows'][-1]['advisory_aliases'].values() for x in xs};assert control['expected_advisory'] in controlids and s['separate_positive_control_detected'] and s['no_package_installed_or_upgraded'] and s['images']=='HOLD/HOLD' and s['finding_disposition']=='OPEN' and not s['production_acceptance']
reportchecked=False
if args.security:
 sec=args.security.resolve();git=lambda *x:subprocess.check_output(['git','-c','safe.directory='+sec.as_posix(),*x],cwd=sec);assert git('show',i['source_setup_packet']+':'+i['source_setup_report'])==(r/'source-setup-report.json').read_bytes();reportchecked=True
sourcechecked=False
if args.application:
 app=args.application.resolve();git=lambda *x:subprocess.check_output(['git','-c','safe.directory='+app.as_posix(),*x],cwd=app)
 for n,h in binding['runtime_subtrees'].items():assert git('rev-parse','HEAD:'+n).decode().strip()==h
 for n,h in binding['files_sha256_lf'].items():assert sha(git('show','HEAD:'+n).replace(b'\r\n',b'\n'))==h
 sourcechecked=True
print(json.dumps(dict(application_source=m['application_source'],payload_hashes=len(m['files_sha256']),installed_coordinates=30,direct=10,transitive=19,installer=1,installed_OSV_IDs_returned=0,separate_positive_control_detected=True,original_setup_report_checked=reportchecked,source_binding_checked=sourcechecked,package_installs_or_upgrades=0,images='HOLD/HOLD',production_acceptance=False)))
