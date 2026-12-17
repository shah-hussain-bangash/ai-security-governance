"""Read public vendor facts for an immutable current-source scan; never build/scan/execute images."""
from pathlib import Path
from html.parser import HTMLParser
from concurrent.futures import ThreadPoolExecutor
from urllib.request import Request,urlopen
from urllib.error import HTTPError,URLError
import datetime,hashlib,json,re,subprocess
ROOT=Path(__file__).resolve().parents[1];REPO=ROOT/'outputs/nexus-security-publication';OLD=REPO/'projects/nexus-ai-control/evidence/forced-surface-7309990-2026-12-17';WORK=ROOT/'work/vendor-refresh-7309990-20261217';WORK.mkdir(exist_ok=False)
git=lambda *a:subprocess.check_output(['git','-c','safe.directory='+REPO.as_posix(),'-c','core.longpaths=true',*a],cwd=REPO)
BASE='7d784cab600dc2efd065bae47575989ebf41c537';assert git('rev-parse','HEAD').decode().strip()==BASE and not git('status','--porcelain').strip()
sha=lambda b:hashlib.sha256(b).hexdigest()
build=json.loads((OLD/'pilot-image-evidence/build-evidence.json').read_text(encoding='utf-8'))
for name,key in [('vulnerabilities.json','scan_sha256'),('sbom.syft.json','sbom_sha256')]:
 p=OLD/'pilot-image-evidence'/name;assert sha(p.read_bytes())==build[key]==sha(git('show',BASE+':'+p.relative_to(REPO).as_posix()))
scan=json.loads((OLD/'pilot-image-evidence/vulnerabilities.json').read_text(encoding='utf-8'));sbom=json.loads((OLD/'pilot-image-evidence/sbom.syft.json').read_text(encoding='utf-8'));artifacts={a['id']:a for a in sbom['artifacts']}
rows=[]
for match in scan['matches']:
 v=match['vulnerability'];p=match['artifact']
 if v['severity']!='High':continue
 assert v['namespace']=='debian:distro:debian:13'
 a=artifacts[p['id']];meta=a['metadata'];assert a['version']==p['version']
 source=meta.get('source') or p['name'];version=meta.get('sourceVersion') or p['version']
 rows.append({'cve':v['id'],'package':p['name'],'binary_version':p['version'],'sbom_artifact_id':p['id'],'source_package_mapping':source,'source_package_mapping_basis':'SBOM Source metadata' if meta.get('source') else 'binary name fallback; source mapping requires review','source_version_explicit_in_sbom':meta.get('sourceVersion') or None,'version_string_used_for_table_match':version,'version_match_basis':'explicit SBOM sourceVersion' if meta.get('sourceVersion') else 'exact binary-version string comparison only; no independent source-build proof','scanner_severity':v['severity'],'scanner_fix':v['fix'],'vendor_url':v['dataSource']})
assert len(rows)==59 and len({r['cve'] for r in rows})==18 and len({r['package'] for r in rows})==21
class Tables(HTMLParser):
 def __init__(self):super().__init__(convert_charrefs=True);self.tables=[];self.table=None;self.row=None;self.cell=None;self.text=[]
 def handle_starttag(self,tag,attrs):
  if tag=='table':self.table=[]
  elif tag=='tr' and self.table is not None:self.row=[]
  elif tag in ('td','th') and self.row is not None:self.cell=[]
 def handle_data(self,data):
  self.text.append(data)
  if self.cell is not None:self.cell.append(data)
 def handle_endtag(self,tag):
  if tag in ('td','th') and self.cell is not None:self.row.append(' '.join(''.join(self.cell).split()));self.cell=None
  elif tag=='tr' and self.row is not None:self.table.append(self.row);self.row=None
  elif tag=='table' and self.table is not None:self.tables.append(self.table);self.table=None
def fetch(cve):
 url='https://security-tracker.debian.org/tracker/'+cve
 result={'cve':cve,'url':url,'checked_at_utc':datetime.datetime.now(datetime.timezone.utc).isoformat()}
 try:
  req=Request(url,headers={'Cache-Control':'no-cache','User-Agent':'NEXUS-evidence-vendor-review/1.0'})
  with urlopen(req,timeout=30) as response:
   raw=response.read(1000001);assert response.status==200 and len(raw)<=1000000;result['http_status']=response.status;result['response_last_modified']=response.headers.get('Last-Modified');result['response_etag']=response.headers.get('ETag')
  (WORK/(cve+'.html')).write_bytes(raw);result['retrieved_html_sha256']=sha(raw)
  parser=Tables();parser.feed(raw.decode('utf-8'))
  tables=[t for t in parser.tables if t and t[0]==['Source Package','Release','Version','Status']]
  assert len(tables)==1,{'table_headers':[t[0] for t in parser.tables if t]}
  source=None;parsed=[]
  for cells in tables[0][1:]:
   if len(cells)==4:
    if cells[0]:
     match=re.match(r'^([a-z0-9.+-]+)',cells[0])
     if not match:raise ValueError('Unexpected vendor source package cell')
     source=match.group(1)
    if not source:raise ValueError('Missing source package before continuation row')
    release,version,status=cells[1:]
   elif len(cells)==3 and source:release,version,status=cells
   else:raise ValueError('Ambiguous vendor row shape')
   parsed.append({'source_package':source,'release':release,'version':version,'status':status})
  packages={r['source_package_mapping'] for r in rows if r['cve']==cve}
  result['trixie_rows']=[p for p in parsed if p['source_package'] in packages and 'trixie' in p['release']]
  result['other_release_fixed_rows']=[p for p in parsed if p['source_package'] in packages and 'trixie' not in p['release'] and p['status']=='fixed']
  result['trixie_policy_codes']=[{'source_package':s,'code':c} for s,c in re.findall(r'\[trixie\]\s*-\s*([a-z0-9.+-]+)\s*<([a-z-]+)>',' '.join(parser.text)) if s in packages]
  result['status']='parsed' if result['trixie_rows'] else 'missing_target_release_rows'
 except (HTTPError,URLError,UnicodeError,ValueError,AssertionError,OSError) as e:
  result['status']='blocked';result['reason']=type(e).__name__+': '+str(e);result['http_status']=getattr(e,'code',result.get('http_status'))
 return result
with ThreadPoolExecutor(max_workers=3) as pool:vendors=list(pool.map(fetch,sorted({r['cve'] for r in rows})))
lookup={v['cve']:v for v in vendors}
for row in rows:
 v=lookup[row['cve']];target=[p for p in v.get('trixie_rows',[]) if p['source_package']==row['source_package_mapping']]
 exact=[p for p in target if p['version']==row['version_string_used_for_table_match']]
 row['exact_version_vendor_rows']=exact;row['current_trixie_vendor_rows']=target
 row['fixed_version_reported_for_target_release']=any(p['status']=='fixed' for p in target)
 if any(p['status']=='vulnerable' for p in exact):row['vendor_binding']='matching_version_string_listed_vulnerable'
 elif any(p['status']=='fixed' for p in exact):row['vendor_binding']='matching_version_string_listed_fixed_requires_scanner_review'
 elif row['fixed_version_reported_for_target_release']:row['vendor_binding']='target_release_fixed_version_reported_version_comparison_pending'
 else:row['vendor_binding']='unresolved_mapping_or_vendor_data'
 row['disposition']='OPEN: scanner finding retained; independent applicability and acceptance pending. No suppression, downgrade or risk acceptance.'
out={'date':'2026-12-17','review_timezone':'Asia/Dubai','checked_at_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'application_source':'7309990cb39bea01586ea3fa5651871504814d56','actual_image_checkout':build['source_revision'],'default_image':build['local_image_id'],'original_scan_date':'2026-12-17','source_security_evidence_commit':BASE,'scan_sha256':build['scan_sha256'],'sbom_sha256':build['sbom_sha256'],'scanner':build['scanner'],'scanner_database':build['scanner_database'],'high_package_advisory_matches':len(rows),'unique_advisories':len(vendors),'unique_binary_packages':len({r['package'] for r in rows}),'source_package_mappings':sorted({r['source_package_mapping'] for r in rows}),'vendor_fetches_parsed':sum(v['status']=='parsed' for v in vendors),'vendor_fetches_blocked_or_unmapped':sum(v['status']!='parsed' for v in vendors),'vendor_version_bindings':{s:sum(r['vendor_binding']==s for r in rows) for s in sorted({r['vendor_binding'] for r in rows})},'vendors':vendors,'rows':rows,'scope':'Fresh official vendor table review of all 59 High matches against the immutable final-source default-image scan/SBOM from 17 December 2026. Vendor observations refreshed on 17 December; original source/image/scan/SBOM/scanner/database dates retained. No image rebuild, scanner/database refresh, runtime probe, package installation or app/production acceptance. Exact strings are compared without Debian version ordering. SourceVersion gaps and mapping provenance are explicit. Other-distribution fixes are not installed Trixie updates; vendor no-dsa/postponed policy does not waive a scanner finding. Executable paths, capabilities, locale/input reachability and native compiler/header applicability remain unmeasured.'}
(WORK/'vendor-review.json').write_text(json.dumps(out,indent=2)+'\n',encoding='utf-8')
print(json.dumps({k:out[k] for k in ['high_package_advisory_matches','unique_advisories','unique_binary_packages','source_package_mappings','vendor_fetches_parsed','vendor_fetches_blocked_or_unmapped','vendor_version_bindings']}))
for v in vendors:
 if v['status']!='parsed':print(json.dumps(v))
