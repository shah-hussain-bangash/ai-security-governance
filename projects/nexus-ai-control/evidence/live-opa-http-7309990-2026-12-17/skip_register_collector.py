from pathlib import Path
from collections import Counter
import hashlib,json,xml.etree.ElementTree as E
r=Path(__file__).resolve().parents[1];core=r/'outputs/nexus-security-publication/projects/nexus-ai-control/evidence/forced-surface-7309990-2026-12-17';reports=['backend-tests-3.12/test-results.xml','backend-tests-3.14/test-results.xml','postgresql-tests/postgresql-ci-results.xml','postgresql-tests/postgresql-recovery-ci-results.xml','windows-local-tests/windows-local-results.xml','browser-tests/browser-results.xml'];allcases={};digests={};counts={}
for n in reports:
 raw=(core/n).read_bytes();digests[n]=hashlib.sha256(raw).hexdigest();tree=E.fromstring(raw);counts[n]={k:sum(int(s.get(k,0)) for s in tree.iter('testsuite')) for k in ['tests','failures','errors','skipped']}
 for x in tree.iter('testcase'):
  key=x.get('classname','')+'.'+x.get('name','');skip=x.find('skipped');state='skipped' if skip is not None else 'failed' if x.find('failure') is not None else 'error' if x.find('error') is not None else 'passed';entry=dict(report=n,status=state)
  if skip is not None:entry.update(reason=skip.get('message',''),detail=skip.text)
  allcases.setdefault(key,[]).append(entry)
skips=[]
for name,records in sorted(allcases.items()):
 if not any(x['status']=='skipped' for x in records):continue
 group=('live-opa-http' if '.test_opa_integration.' in name else 'disposable-keycloak' if '.test_keycloak_integration.' in name else 'real-ocr' if '.test_ingestion.' in name else 'postgresql-specific' if '.test_ci_postgresql_recovery.' in name or '.test_postgresql_concurrency.' in name else 'windows-specific' if '.test_local_worker_identity.' in name or '.test_windows_local_shutdown.' in name else 'sqlite-specific' if '.test_request_key_migration.' in name else 'launcher-platform-specific' if '.test_local_runtime.' in name else 'UNCLASSIFIED')
 assert group!='UNCLASSIFIED',name
 skips.append(dict(test=name,group=group,skip_occurrences=[x for x in records if x['status']=='skipped'],passing_other_reports=[x['report'] for x in records if x['status']=='passed'],unexecuted_in_selected_hosted_reports=not any(x['status']=='passed' for x in records)))
out=dict(application_source='7309990cb39bea01586ea3fa5651871504814d56',core_security_revision='c459de06b157a643bfe34fbfb2856dee0285f9cb',ci_run_id=49985034481,report_sha256=digests,reported_counts=counts,unique_test_names_with_skips=len(skips),skipped_occurrences=sum(len(x['skip_occurrences']) for x in skips),unique_skipped_cases_with_other_report_pass=sum(bool(x['passing_other_reports']) for x in skips),unique_unexecuted_cases=sum(x['unexecuted_in_selected_hosted_reports'] for x in skips),unexecuted_by_group=dict(Counter(x['group'] for x in skips if x['unexecuted_in_selected_hosted_reports'])),cases=skips,scope='Static cross-report audit of the six retained XMLs from the one exact-source hosted run. Matching qualified test names identify alternative report passes,not unique business workflows,equivalent fixtures or production acceptance. Original skips are preserved,never converted into passes;no fresh tests/network/provider execution.')
assert out['skipped_occurrences']==62 and out['unique_unexecuted_cases']==10 and out['unexecuted_by_group']=={'real-ocr':1,'disposable-keycloak':6,'live-opa-http':3}
(r/'work/opa-http-7309990-20261217/skip-register.json').write_bytes((json.dumps(out,indent=2)+'\n').encode());print(json.dumps({k:v for k,v in out.items() if k not in ['cases','report_sha256','reported_counts','scope']}))
