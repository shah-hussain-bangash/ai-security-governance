"""Read-only public OSV coordinate queries over frozen fresh-install metadata."""
from pathlib import Path
from urllib.request import Request,urlopen
from urllib.parse import quote
import datetime,hashlib,json,re,subprocess
r=Path(__file__).resolve().parents[1];a=r/'outputs/nexus-procurement-candidate';b=r/'outputs/nexus-security-publication';task=r/'work/python-advisories-7309990-20261217';task.mkdir(exist_ok=False);sha=lambda x:hashlib.sha256(x).hexdigest();normal=lambda x:re.sub(r'[-_.]+','-',x).lower()
reportpath='projects/nexus-ai-control/evidence/fresh-local-setup-7309990-2026-12-17/setup-report.json';report=(b/reportpath).read_bytes();d=json.loads(report);assert d['application_source']=='7309990cb39bea01586ea3fa5651871504814d56'
def git(repo,*x):return subprocess.check_output(['git','-c','safe.directory='+repo.as_posix(),*x],cwd=repo)
assert report==git(b,'show','621de83978ef57051ec38cdc80fd72793358930c:'+reportpath)
requirements=git(a,'show','7309990cb39bea01586ea3fa5651871504814d56:backend/requirements.txt').replace(b'\r\n',b'\n');assert sha(requirements)==d['requirements_sha256'];direct={}
for line in requirements.decode().splitlines():
 match=re.fullmatch(r'([A-Za-z0-9._-]+)(?:\[[^\]]+\])?==([^\s;]+)',line);assert match;direct[normal(match[1])]=match[2]
coordinates=[]
for item in d['installed_distributions']:
 name,version=item.split('==');name=normal(name);assert name not in {x['name'] for x in coordinates}
 if name in direct:assert version==direct[name]
 coordinates.append({'name':name,'version':version,'installed_name_version':item,'role':'direct' if name in direct else 'installer' if name=='pip' else 'transitive','installed':True})
assert len(coordinates)==30 and len(direct)==10 and set(direct)<={x['name'] for x in coordinates}
control={'name':'pip','version':'25.0.1','role':'positive-control','installed':False,'expected_advisory':'GHSA-4xh5-x5gv-qwph','purpose':'Known affected package coordinate from a published advisory;not installed by this task and not attributed to the fresh Windows runtime.'};query=lambda x:{'package':{'ecosystem':'PyPI','name':x['name']},'version':x['version']}
frozen={'application_source':d['application_source'],'source_setup_packet':'621de83978ef57051ec38cdc80fd72793358930c','source_setup_report':reportpath,'source_report_sha256':sha(report),'requirements_sha256_lf':sha(requirements),'measured_runtime_python':d['python'],'prepared_at_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'coordinates':coordinates,'separate_positive_control':control,'query_count':31,'protocol_frozen_before_network':True,'bounds':{'request_timeout_seconds':30,'response_bytes':4194304,'pagination_rounds':5,'max_advisory_details':150},'scope':'Public package name/version queries only,from actual fresh Windows runtime inventory. Not a new install,pip consistency check,image/runtime/native library scan,exploitability,OS/CPython/wheel provenance or accepted risk. Dev dependencies outside this measured environment are excluded.'};(task/'input.json').write_bytes((json.dumps(frozen,indent=2)+'\n').encode());(task/'source-setup-report.json').write_bytes(report);(task/'requirements.txt').write_bytes(requirements)
receipts=[]
def request(label,url,payload=None):
 started=datetime.datetime.now(datetime.timezone.utc).isoformat();rawbody=json.dumps(payload,separators=(',',':')).encode() if payload is not None else None
 if rawbody is not None:(task/(label+'-request.json')).write_bytes(rawbody)
 row={'label':label,'url':url,'method':'POST' if payload is not None else 'GET','started_at_utc':started,'request_sha256':sha(rawbody) if rawbody is not None else None}
 try:
  req=Request(url,data=rawbody,headers={'Content-Type':'application/json','Accept':'application/json','Cache-Control':'no-cache','User-Agent':'NEXUS-public-coordinate-audit/1'})
  with urlopen(req,timeout=30) as response:
   raw=response.read(4194305);assert len(raw)<=4194304 and response.status==200;row.update(http_status=response.status,response_date=response.headers.get('Date'),etag=response.headers.get('ETag'),response_sha256=sha(raw),response_bytes=len(raw))
  parsed=json.loads(raw);(task/(label+'-response.json')).write_bytes(raw);row['status']='received';return parsed
 except Exception as e:row.update(status='blocked',failure_category=type(e).__name__);return None
 finally:row['ended_at_utc']=datetime.datetime.now(datetime.timezone.utc).isoformat();receipts.append(row)
allinputs=coordinates+[control];found=[{} for _ in allinputs];pending=[(i,query(x)) for i,x in enumerate(allinputs)];blocked=False
for page in range(5):
 if not pending:break
 response=request('batch-'+str(page),'https://api.osv.dev/v1/querybatch',{'queries':[x[1] for x in pending]})
 if not isinstance(response,dict) or not isinstance(response.get('results'),list) or len(response['results'])!=len(pending):blocked=True;break
 nextpending=[]
 for (index,q),item in zip(pending,response['results']):
  if not isinstance(item,dict) or 'error' in item:blocked=True;continue
  for entry in item.get('vulns',[]):
   if not isinstance(entry,dict) or not re.fullmatch(r'[A-Za-z0-9._:-]+',entry.get('id','')):blocked=True;continue
   found[index][entry['id']]=entry
  if item.get('next_page_token'):nextpending.append((index,{**q,'page_token':item['next_page_token']}))
 pending=nextpending
if pending:blocked=True
ids=sorted({n for row in found for n in row});details={}
if len(ids)>150:blocked=True
else:
 for i,identifier in enumerate(ids):
  value=request('advisory-'+str(i),'https://api.osv.dev/v1/vulns/'+quote(identifier,safe=''))
  if not isinstance(value,dict) or value.get('id')!=identifier:blocked=True
  else:details[identifier]=value
rows=[]
for coordinate,hits in zip(allinputs,found):
 rows.append({**coordinate,'osv_ids':sorted(hits),'matches':list(hits.values()),'advisory_aliases':{i:details[i].get('aliases',[]) for i in hits if i in details},'disposition':'OPEN; no suppression or risk acceptance' if hits else 'No OSV IDs returned in this query scope;not proof of security or complete coverage'})
control_ids=set(rows[-1]['osv_ids'])|{x for xs in rows[-1]['advisory_aliases'].values() for x in xs};positive=control['expected_advisory'] in control_ids
out={'application_source':d['application_source'],'input_sha256':sha((task/'input.json').read_bytes()),'completed_at_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'status':'BLOCKED_OR_INCOMPLETE' if blocked or not positive else 'COMPLETE','coordinates_queried':30,'direct':10,'transitive':19,'installer':1,'installed_coordinates_with_matches':sum(bool(x['osv_ids']) for x in rows[:-1]),'installed_match_records':sum(len(x['osv_ids']) for x in rows[:-1]),'installed_unique_ids':sorted({i for x in rows[:-1] for i in x['osv_ids']}),'separate_positive_control_detected':positive,'rows':rows,'receipts':receipts,'osv_database_global_version':'Not exposed by querybatch API;raw response hashes/date and each advisory modified field retained.','no_package_installed_or_upgraded':True,'images':'HOLD/HOLD','finding_disposition':'OPEN','production_acceptance':False,'scope':frozen['scope']+' Batch results are OSV version-coordinate matches,not a qualified installed vulnerability or reachability/native applicability verdict. No matched IDs is limited to the recorded query/service coverage. Positive control is a query only,never installed.'};(task/'summary.json').write_bytes((json.dumps(out,indent=2)+'\n').encode());print(json.dumps({k:v for k,v in out.items() if k not in ['rows','receipts','scope','input_sha256']}));print(json.dumps({'installed_matches':[{'package':x['name'],'version':x['version'],'ids':x['osv_ids']} for x in rows[:-1] if x['osv_ids']]}))
