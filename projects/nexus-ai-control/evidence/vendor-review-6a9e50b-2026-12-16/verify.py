"""Read-only vendor-row/source binding audit; no network,image or runtime execution."""
from pathlib import Path
import argparse,collections,csv,hashlib,json,re,subprocess
from table_parser import Tables
sha=lambda b:hashlib.sha256(b).hexdigest()
def main():
 parser=argparse.ArgumentParser();parser.add_argument('--security',type=Path,required=True);parser.add_argument('--packet',type=Path,required=True);parser.add_argument('--raw-vendor-pages',type=Path);args=parser.parse_args();security=args.security.resolve();packet=args.packet.resolve()
 def data(n):return json.loads((packet/n).read_bytes())
 def blob(n,rev):return subprocess.check_output(['git','-c','safe.directory='+security.as_posix(),'show',rev+':'+n],cwd=security)
 m=data('manifest.json')
 for n,h in m['files_sha256'].items():
  p=(packet/n).resolve();assert p.is_relative_to(packet) and sha(p.read_bytes())==h,n
 b=data('source-image-binding.json');review=data('vendor-review.json');delta=data('vendor-delta.json');image=b['default_image'];assert b['application_source']==review['application_source']==m['application_source']=='6a9e50b14fcffe078f38d75bd3813ed90d6a4b44'
 ci_raw=blob(b['source_ci_path'],b['source_security_publication']);assert sha(ci_raw)==b['source_ci_sha256'];ci=json.loads(ci_raw);assert ci['source']==b['application_source'] and ci['tree']==b['source_tree'] and ci['actual_checkout']==b['actual_ci_checkout'] and ci['images']['default']==image
 scan_raw=blob(b['scan_path'],b['source_security_publication']);sbom_raw=blob(b['sbom_path'],b['source_security_publication']);assert sha(scan_raw)==image['scan_sha256']==review['scan_sha256'] and sha(sbom_raw)==image['sbom_sha256']==review['sbom_sha256'];scan=json.loads(scan_raw);sbom=json.loads(sbom_raw);artifacts={a['id']:a for a in sbom['artifacts']};high=[x for x in scan['matches'] if x['vulnerability']['severity']=='High'];assert len(high)==len(review['rows'])==58
 expected=collections.Counter((x['vulnerability']['id'],x['artifact']['name'],x['artifact']['version'],x['artifact']['id']) for x in high);actual=collections.Counter((x['cve'],x['package'],x['binary_version'],x['sbom_artifact_id']) for x in review['rows']);assert expected==actual
 vendors={v['cve']:v for v in review['vendors']};assert len(vendors)==17 and all(v['http_status']==200 and v['status']=='parsed' for v in vendors.values());assert len({x['package'] for x in review['rows']})==21 and len({x['source_package_mapping'] for x in review['rows']})==7
 for row in review['rows']:
  a=artifacts[row['sbom_artifact_id']];metadata=a['metadata'];assert row['source_package_mapping']==(metadata.get('source') or a['name']) and row['source_version_explicit_in_sbom']==(metadata.get('sourceVersion') or None) and row['version_string_used_for_table_match']==(metadata.get('sourceVersion') or a['version'])
  matches=[x for x in vendors[row['cve']]['trixie_rows'] if x['source_package']==row['source_package_mapping']];assert matches==row['current_trixie_vendor_rows'];exact=[x for x in matches if x['version']==row['version_string_used_for_table_match']];assert exact==row['exact_version_vendor_rows'] and any(x['status']=='vulnerable' for x in exact) and not any(x['status']=='fixed' for x in matches);assert row['disposition'].startswith('OPEN:') and row['vendor_binding']=='matching_version_string_listed_vulnerable'
 assert sum(bool(x['source_version_explicit_in_sbom']) for x in review['rows'])==10 and sum(not bool(x['source_version_explicit_in_sbom']) for x in review['rows'])==48 and sum(x['source_package_mapping_basis'].startswith('binary') for x in review['rows'])==4
 rows=list(csv.DictReader((packet/'high-match-review.csv').read_text(encoding='utf-8').splitlines()));assert len(rows)==58 and all(x['disposition']=='OPEN' for x in rows)
 previous=blob(delta['previous_review_path'],b['source_security_publication']);assert sha(previous)==delta['previous_review_sha256'];before={v['cve']:v for v in json.loads(previous)['vendors']};assert not delta['target_row_changes'] and not delta['target_policy_changes'] and len(delta['raw_page_hashes_changed'])==4
 for cve,v in vendors.items():assert v['trixie_rows']==before[cve]['trixie_rows'] and v['trixie_policy_codes']==before[cve]['trixie_policy_codes']
 raw_checked=0
 if args.raw_vendor_pages:
  raw_root=args.raw_vendor_pages.resolve()
  for cve,v in vendors.items():
   assert re.fullmatch(r'CVE-\d{4}-\d{4,}',cve);p=(raw_root/(cve+'.html')).resolve();assert p.parent==raw_root;raw=p.read_bytes();assert sha(raw)==v['retrieved_html_sha256'];table=Tables();table.feed(raw.decode('utf-8'));tables=[t for t in table.tables if t and t[0]==['Source Package','Release','Version','Status']];assert len(tables)==1;source=None;parsed=[]
   for cells in tables[0][1:]:
    if len(cells)==4:
     if cells[0]:source=re.match(r'^([a-z0-9.+-]+)',cells[0]).group(1)
     release,version,status=cells[1:]
    else:assert len(cells)==3 and source;release,version,status=cells
    assert source;parsed.append(dict(source_package=source,release=release,version=version,status=status))
   packages={x['source_package_mapping'] for x in review['rows'] if x['cve']==cve};assert [x for x in parsed if x['source_package'] in packages and 'trixie' in x['release']]==v['trixie_rows'];policies=[dict(source_package=s,code=c) for s,c in re.findall(r'\[trixie\]\s*-\s*([a-z0-9.+-]+)\s*<([a-z-]+)>',' '.join(table.text)) if s in packages];assert policies==v['trixie_policy_codes'];raw_checked+=1
 access=data('docker-access.json');assert access['elevated_readonly_retry']['server_version']=='29.8.2' and access['server_platform']['value']=='linux/x86_64' and len(access['image_lookups'])==3 and all(x['exit_code']==1 and x['result']=='No such image' for x in access['image_lookups']) and access['containers_started']==access['images_pulled_or_built']==0 and not access['existing_services_changed'] and not access['credentials_or_settings_changed']
 assert review['configured_apt_query']=='NOT_RUN' and review['new_exact_image_execution']=='NOT_RUN' and not review['new_build_scan_or_database_refresh']
 print(json.dumps(dict(audit='PASSED',application_source=review['application_source'],packet_hashes_verified=len(m['files_sha256']),vendor_pages_observed=17,high_rows_bound=58,explicit_source_version_rows=10,binary_version_fallback_rows=48,source_mapping_fallback_rows=4,target_release_fixed_rows_reported=0,raw_html_hashes_verified=raw_checked,raw_vendor_tables_reparsed=raw_checked,raw_html_validation='VERIFIED_LOCAL_CAPTURE' if raw_checked else 'NOT_RUN_RAW_HTML_NOT_SUPPLIED',all_findings='OPEN',image_adoption='HOLD',configured_apt_query='NOT_RUN',new_build_scan_runtime_tests=0,scope='Hash/metadata/exact-version/table consistency,not Debian version ordering,APT availability,native applicability,independent review or risk acceptance.')))
if __name__=='__main__':main()
