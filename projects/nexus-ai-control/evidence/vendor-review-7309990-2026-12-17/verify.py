"""Offline vendor table/hash/source consistency. No fetch/build/scan/application execution."""
from pathlib import Path
from html.parser import HTMLParser
import argparse,hashlib,json,re,subprocess,sys
if sys.flags.optimize:raise SystemExit('Run without -O')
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
p=argparse.ArgumentParser();p.add_argument('--security',type=Path);p.add_argument('--application',type=Path);args=p.parse_args();r=Path(__file__).resolve().parent;sha=lambda x:hashlib.sha256(x).hexdigest();data=lambda n:json.loads((r/n).read_bytes());m=data('manifest.json')
for n,h in m['files_sha256'].items():
 q=(r/n).resolve();assert q.is_relative_to(r) and not q.is_symlink() and sha(q.read_bytes())==h,n
d=data('default-review.json');e=data('experimental-review.json');initial=data('experimental-initial.json');binding=data('image-binding.json');source=data('source-binding.json');assert d['application_source']==e['application_source']==binding['application_source']==source['application_source']==m['application_source']=='7309990cb39bea01586ea3fa5651871504814d56'
assert len(d['rows'])==59 and len(d['vendors'])==18 and len(e['rows'])==2 and d['vendor_version_bindings']=={'matching_version_string_listed_vulnerable':59} and all(x['disposition'].startswith('OPEN') for x in d['rows']+e['rows'])
for v in d['vendors']:
 raw=(r/'vendor-html'/(v['cve']+'.html')).read_bytes();assert sha(raw)==v['retrieved_html_sha256'] and v['status']=='parsed';p=Tables();p.feed(raw.decode());tables=[t for t in p.tables if t and t[0]==['Source Package','Release','Version','Status']];assert len(tables)==1;package=None;parsed=[]
 for cells in tables[0][1:]:
  if len(cells)==4:
   if cells[0]:package=re.match(r'^([a-z0-9.+-]+)',cells[0]).group(1)
   release,version,status=cells[1:]
  elif len(cells)==3 and package:release,version,status=cells
  else:raise AssertionError('Unexpected vendor row')
  parsed.append(dict(source_package=package,release=release,version=version,status=status))
 packages={x['source_package_mapping'] for x in d['rows'] if x['cve']==v['cve']};target=[x for x in parsed if x['source_package'] in packages and 'trixie' in x['release']];assert target==v['trixie_rows'] and not any(x['status']=='fixed' for x in target)
for row in d['rows']:
 v=next(x for x in d['vendors'] if x['cve']==row['cve']);target=[x for x in v['trixie_rows'] if x['source_package']==row['source_package_mapping']];exact=[x for x in target if x['version']==row['version_string_used_for_table_match']];assert exact==row['exact_version_vendor_rows'] and any(x['status']=='vulnerable' for x in exact) and not row['fixed_version_reported_for_target_release']
assert {x['status'] for x in initial['rows']}=={'blocked','missing_target_release_row'} and next(x for x in initial['rows'] if x['status']=='blocked')['failure_category']=='TimeoutError'
for v in e['rows']:
 raw=(r/'vendor-html'/v['raw_file']).read_bytes();assert sha(raw)==v['retrieved_html_sha256'] and v['status']=='parsed';p=Rows();p.feed(raw.decode());package=None;target=[]
 for cells in p.rows:
  if len(cells)==3:
   if cells[0] and cells[0]!='^':package=cells[0]
   release,status=cells[1:]
  elif len(cells)==2 and package:release,status=cells
  else:continue
  if '26.04' in release:target.append(dict(source_package=package,release=release,status=status))
 assert target==v['target_release_rows']==[dict(source_package='coreutils',release='26.04 LTS resolute',status='Fixed in 9.7-3ubuntu2.1')] and v['sbom_artifact']['metadata']['source']=='coreutils-from' and v['sbom_artifact']['metadata']['sourceVersion']=='0.0.0~ubuntu25'
scan_checked=False
if args.security:
 original=args.security.resolve()/binding['source_packet_folder']
 for kind,folder,buildname in [('default','pilot-image-evidence','build-evidence.json'),('experimental','candidate-image-evidence','candidate-build-evidence.json')]:
  build=json.loads((original/folder/buildname).read_bytes());assert build==binding[kind] and build['source_revision']==m['application_source'];assert sha((original/folder/'vulnerabilities.json').read_bytes())==build['scan_sha256'] and sha((original/folder/'sbom.syft.json').read_bytes())==build['sbom_sha256']
  scan=json.loads((original/folder/'vulnerabilities.json').read_bytes());sbom=json.loads((original/folder/'sbom.syft.json').read_bytes());artifacts={x['id']:x for x in sbom['artifacts']}
  selected=[x for x in scan['matches'] if x['vulnerability']['severity']=='High'] if kind=='default' else [x for x in scan['matches'] if x['vulnerability'].get('fix',{}).get('state')=='fixed'];assert len(selected)==(59 if kind=='default' else 2)
  for x in selected:
   if kind=='default':assert any(row['cve']==x['vulnerability']['id'] and row['package']==x['artifact']['name'] and row['binary_version']==x['artifact']['version'] and row['scanner_fix']==x['vulnerability']['fix'] and row['sbom_artifact_id']==x['artifact']['id'] for row in d['rows'])
   else:assert any(row['cve']==x['vulnerability']['id'] and row['scanner_fix']==x['vulnerability']['fix'] and row['sbom_artifact']['metadata']==artifacts[x['artifact']['id']]['metadata'] for row in e['rows'])
 scan_checked=True
source_checked=False
if args.application:
 app=args.application.resolve();git=lambda *x:subprocess.check_output(['git','-c','safe.directory='+app.as_posix(),*x],cwd=app)
 for n,h in source['runtime_subtrees'].items():assert git('rev-parse','HEAD:'+n).decode().strip()==h
 for n,h in source['files_sha256_lf'].items():assert sha(git('show','HEAD:'+n).replace(b'\r\n',b'\n'))==h
 source_checked=True
assert m['image_adoption']=={'default':'HOLD','experimental':'HOLD'} and m['finding_disposition']=='OPEN' and not m['production_acceptance']
print(json.dumps(dict(application_source=m['application_source'],payload_files=len(m['files_sha256']),vendor_pages_reparsed=20,default_high_matches=59,selected_trixie_fixed_rows=0,experimental_vendor_fixed_rows=2,initial_timeout_retained=1,initial_extraction_failure_retained=1,scan_binding_checked=scan_checked,source_binding_checked=source_checked,images='HOLD/HOLD',finding_disposition='OPEN',production_acceptance=False)))
