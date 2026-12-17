from pathlib import Path
import argparse,hashlib,json,subprocess,xml.etree.ElementTree as ET
p=argparse.ArgumentParser();p.add_argument('--packet',required=True);p.add_argument('--application',required=True);a=p.parse_args();d=Path(a.packet);app=Path(a.application);h=lambda b:hashlib.sha256(b).hexdigest();m=json.loads((d/'manifest.json').read_bytes())
for n,v in m['files_sha256'].items():assert h((d/n).read_bytes())==v,n
g=lambda *args:subprocess.check_output(['git','-c','safe.directory='+app.as_posix(),*args],cwd=app)
r=json.loads((d/'run.json').read_bytes());v=json.loads((d/'validation.json').read_bytes());receipt=json.loads((d/'capture-receipt.json').read_bytes());source=r['application_source']
for n,t in r['source_subtrees'].items():assert g('rev-parse','HEAD:'+n).decode().strip()==t==g('rev-parse',source+':'+n).decode().strip()
for n,w in r['test_files_sha256'].items():
 b=(d/'source'/Path(n).name).read_bytes();assert h(b)==w and b.replace(b'\r\n',b'\n')==g('show',source+':'+n).replace(b'\r\n',b'\n')
for n,count in [('verified.xml',4),('confirmation.xml',1)]:
 s=ET.parse(d/n).getroot().find('testsuite');assert [int(s.attrib[k]) for k in ['tests','failures','errors','skipped']]==[count,0,0,0]
 for prop in s.findall('properties/property'):
  f=json.loads(prop.attrib['value']);assert f['action_status']==f['approval_status']=='expired' and f['attempts']==f['mock_dispatch_calls']==0 and not f['browser_errors'] and f['audit_events']==['policy.require_approval','approval.required','approval.expired']
for n,w in receipt['files_sha256'].items():assert h((app/'docs/evidence/expiry-ui-e2835ac-captures-2026-12-14'/n).read_bytes())==w
assert receipt['production_assets_sha256']==r['production_assets_sha256'] and len(receipt['production_assets_sha256'])==14 and len(receipt['files_sha256'])==8 and len(v['all_capture_sha256'])==10
for n,w in v['all_capture_sha256'].items():assert h((d/n).read_bytes())==w
assert v['expired_outcome_usability'].startswith('OPEN') and v['both_images']=='HOLD'
print(json.dumps(dict(audit='PASSED',packet_hashes_verified=len(m['files_sha256']),original_cases_passed=4,repeated_case_passed=1,selected_captures_verified=8,retained_captures_verified=10,production_asset_receipt_entries=14,current_product_subtrees_match=True,expired_usability='OPEN',scope='Offline consistency audit;no new runtime test or independent visual/accessibility attestation.')))
