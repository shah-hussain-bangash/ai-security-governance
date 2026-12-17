from pathlib import Path
from html.parser import HTMLParser
from urllib.request import Request,urlopen
import ast,datetime,hashlib,json
r=Path(__file__).resolve().parents[1];work=r/'work/vendor-refresh-7309990-20261217';original=json.loads((work/'experimental-vendor-review.json').read_bytes());ns={'HTMLParser':HTMLParser};node=next(x for x in ast.parse((r/'work/fetch_7309990_experimental_vendor.py').read_text()).body if isinstance(x,ast.ClassDef));exec(compile(ast.Module(body=[node],type_ignores=[]),'trusted_local_parser','exec'),ns);rows=[]
for prior in original['rows']:
 record=dict(prior);record['initial_attempt_status']=prior['status'];record['initial_failure_category']=prior.get('failure_category');record['corrected_at_utc']=datetime.datetime.now(datetime.timezone.utc).isoformat();path=work/(prior['cve']+'.html')
 if not path.exists():
  try:
   with urlopen(Request(prior['url'],headers={'Cache-Control':'no-cache','User-Agent':'NEXUS-vendor-review/1'}),timeout=20) as response:
    raw=response.read(1000001);assert len(raw)<=1000000;record.update(http_status=response.status,response_etag=response.headers.get('ETag'),response_last_modified=response.headers.get('Last-Modified'),retrieved_html_sha256=hashlib.sha256(raw).hexdigest())
   path=work/('retry-'+prior['cve']+'.html');path.write_bytes(raw);record['raw_file']=path.name;record['retry_status']='http_received'
  except Exception as e:record.update(status='blocked',retry_status='blocked',retry_failure_category=type(e).__name__);rows.append(record);continue
 else:
  raw=path.read_bytes();assert hashlib.sha256(raw).hexdigest()==prior['retrieved_html_sha256'];record.update(raw_file=path.name,retry_status='not_needed_retained_response_reparsed')
 p=ns['Rows']();p.feed(raw.decode());source=None;selected=[]
 for cells in p.rows:
  if len(cells)==3:
   if cells[0] and cells[0]!='^':source=cells[0]
   release,status=cells[1:]
  elif len(cells)==2 and source:release,status=cells
  else:continue
  if '26.04' in release:selected.append({'source_package':source,'release':release,'status':status})
 record.update(status='parsed' if selected else 'missing_target_release_row',target_release_rows=selected,parser_correction='Support two-cell continuation rows under the preceding source-package cell; initial attempt retained unchanged.');rows.append(record)
out={**original,'rows':rows,'initial_attempt_receipt':'experimental-vendor-review.json','scope':original['scope']+' Original timeout/extraction results retained; one bounded timeout retry and one reparse of the saved response. No application test retry or finding disposition change.'};(work/'experimental-vendor-corrected.json').write_bytes((json.dumps(out,indent=2)+'\n').encode());print(json.dumps({'parsed':sum(x['status']=='parsed' for x in rows),'blocked_or_unmapped':sum(x['status']!='parsed' for x in rows),'rows':[{k:x.get(k) for k in ['cve','status','retry_status','target_release_rows']} for x in rows]}))
