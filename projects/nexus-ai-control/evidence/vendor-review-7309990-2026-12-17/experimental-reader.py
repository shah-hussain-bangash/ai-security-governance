from pathlib import Path
from html.parser import HTMLParser
from urllib.request import Request,urlopen
from concurrent.futures import ThreadPoolExecutor
import datetime,hashlib,json
r=Path(__file__).resolve().parents[1];root=r/'outputs/nexus-security-publication/projects/nexus-ai-control/evidence/forced-surface-7309990-2026-12-17';work=r/'work/vendor-refresh-7309990-20261217';sha=lambda x:hashlib.sha256(x).hexdigest()
build=json.loads((root/'candidate-image-evidence/candidate-build-evidence.json').read_bytes());scanraw=(root/'candidate-image-evidence/vulnerabilities.json').read_bytes();sbomraw=(root/'candidate-image-evidence/sbom.syft.json').read_bytes();assert sha(scanraw)==build['scan_sha256'] and sha(sbomraw)==build['sbom_sha256'];scan=json.loads(scanraw);sbom=json.loads(sbomraw);artifacts={x['id']:x for x in sbom['artifacts']};matches=[x for x in scan['matches'] if x['vulnerability'].get('fix',{}).get('state')=='fixed'];assert len(matches)==2 and {x['vulnerability']['id'] for x in matches}=={'CVE-2025-5278','CVE-2026-56391'}
class Rows(HTMLParser):
 def __init__(self):super().__init__(convert_charrefs=True);self.rows=[];self.row=None;self.cell=None
 def handle_starttag(self,t,a):
  if t=='tr':self.row=[]
  elif t in ('td','th') and self.row is not None:self.cell=[]
 def handle_data(self,v):
  if self.cell is not None:self.cell.append(v)
 def handle_endtag(self,t):
  if t in ('td','th') and self.cell is not None:self.row.append(' '.join(''.join(self.cell).split()));self.cell=None
  elif t=='tr' and self.row is not None:self.rows.append(self.row);self.row=None
def fetch(match):
 v=match['vulnerability'];artifact=artifacts[match['artifact']['id']];url=v['dataSource'];assert url=='https://ubuntu.com/security/'+v['id'];record={'cve':v['id'],'url':url,'checked_at_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'scanner_severity':v['severity'],'scanner_fix':v['fix'],'sbom_artifact':{'id':artifact['id'],'name':artifact['name'],'version':artifact['version'],'metadata':artifact['metadata']},'disposition':'OPEN; vendor coreutils fix is not proof for installed coreutils-from transition package or effective executable/native build.'}
 try:
  with urlopen(Request(url,headers={'Cache-Control':'no-cache','User-Agent':'NEXUS-vendor-review/1'}),timeout=30) as response:
   raw=response.read(1000001);assert len(raw)<=1000000;record.update(http_status=response.status,response_etag=response.headers.get('ETag'),response_last_modified=response.headers.get('Last-Modified'),retrieved_html_sha256=sha(raw))
  (work/(v['id']+'.html')).write_bytes(raw);p=Rows();p.feed(raw.decode());source=None;selected=[]
  for row in p.rows:
   if len(row)!=3:continue
   if row[0] and row[0]!='^':source=row[0]
   if '26.04' in row[1]:selected.append({'source_package':source,'release':row[1],'status':row[2]})
  record.update(status='parsed' if selected else 'missing_target_release_row',target_release_rows=selected)
 except Exception as e:record.update(status='blocked',failure_category=type(e).__name__)
 return record
with ThreadPoolExecutor(max_workers=2) as pool:rows=list(pool.map(fetch,matches))
out={'application_source':build['source_revision'],'experimental_image':build['local_image_id'],'scan_sha256':build['scan_sha256'],'sbom_sha256':build['sbom_sha256'],'rows':rows,'scope':'Two scanner-fixed experimental matches only; remaining experimental findings,Python/pip findings and package-index candidate availability are not refreshed. Vendor page facts are not installed fixes,version-order comparison,ABI/executable/source-build provenance or risk acceptance. No install/build/scan/runtime/acceptance.'};(work/'experimental-vendor-review.json').write_bytes((json.dumps(out,indent=2)+'\n').encode());print(json.dumps({'rows':len(rows),'parsed':sum(x['status']=='parsed' for x in rows),'blocked':sum(x['status']!='parsed' for x in rows),'target_rows':[x.get('target_release_rows') for x in rows]}))
