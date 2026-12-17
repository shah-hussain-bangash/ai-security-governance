"""Audit retained reports only. No application imports, network, database or model calls."""
from pathlib import Path
import argparse,hashlib,json,xml.etree.ElementTree as ET
PINS={'ci-completion.json': '4b79b300abb0e5e6100dd07b9a06fbf413309777037812977ff9312457af8d74', 'backend-tests-3.12/test-results.xml': '386e5e0677c09d3933ce6cece2edc1443c4c2dfca78671e16932715d5bd81c3b', 'backend-tests-3.14/test-results.xml': 'b15e9eba51d044a8efd4a45b230e9394d530aee83419a935fc7b1161789612e9', 'postgresql-tests/postgresql-ci-results.xml': '6de2d68d70a0b955f0adac20d89004036ff0bf46bfc65e762dd9f7e1f828ca08', 'postgresql-tests/postgresql-recovery-ci-results.xml': 'adfdfc9d2eb6fcad63fbe8f4433b083adf91eb9ad6440788fd895810ad829c05', 'browser-tests/browser-results.xml': 'b10f88ab001941e5fad9b1af42dbba3bdb5617fd016eca57eba3ca34d2d63a94', 'windows-local-tests/windows-local-results.xml': 'bac0983ae7d3c1c394eda35e8e8cd992434f49bf8b8535ddcd2d5c43f50b5292'}
SOURCE='b676f65654c2c2e881230622f9043b797e005767'
def require(ok,message):
    if not ok:raise ValueError(message)
def group(c):
    module=c.get('classname','').split('.')[-1]
    if module.startswith('test_backup_') or module in ('test_encrypted_backup','test_offline_backup_inspection'):return 'backup_and_inspection'
    if module=='test_isolated_recovery_copy':return 'isolated_sqlite_copy'
    if module in ('test_recovery_drill','test_recovery_evidence_verifier'):return 'synthetic_recovered_api_and_evidence'
    if module=='test_docker_recovery_tooling':return 'container_tooling_guards'
    if module=='test_ci_postgresql_recovery':return 'postgresql_actual_rehearsal' if c.get('name')=='test_ci_encrypted_postgresql_recovery_and_failed_restore_rollback' else 'postgresql_safety_cases'
    if module=='test_windows_local_shutdown':return 'native_windows_owned_shutdown'
    if c.get('classname')=='browser_tests.test_governed_purchase':return 'browser_controlled_worker_replacement'
    return None
def audit(root):
    blobs={}
    for name,digest in PINS.items():
        raw=(root/name).read_bytes();require(hashlib.sha256(raw).hexdigest()==digest,'Retained input hash mismatch: '+name);blobs[name]=raw
    completion=json.loads(blobs['ci-completion.json'])
    require(completion['application_source']==SOURCE and completion['tree_equal_to_application'],'Wrong assessed source')
    require(completion['run']['id']==48721936306 and completion['run']['conclusion']=='success','Wrong CI run')
    out={'assessed_application_source':SOURCE,'actual_checkout':completion['actual_checkout'],'tree':completion['tree'],'original_ci_run':completion['run']['html_url'],'input_sha256':PINS,'reports':{}}
    for name,raw in blobs.items():
        if not name.endswith('.xml'):continue
        allcases=ET.fromstring(raw).findall('.//testcase');rows=[];groups={}
        for c in allcases:
            g=group(c)
            if not g:continue
            status='error' if c.find('error') is not None else 'failure' if c.find('failure') is not None else 'skipped' if c.find('skipped') is not None else 'passed'
            skipped=c.find('skipped')
            row={'class':c.get('classname'),'name':c.get('name'),'scope':g,'status':status,'junit_seconds':float(c.get('time','0'))}
            if skipped is not None:row['skip_reason']=skipped.get('message') or (skipped.text or '').strip()
            rows.append(row);counts=groups.setdefault(g,{'passed':0,'skipped':0,'failure':0,'error':0});counts[status]+=1
        require(not any(r['status'] in ('failure','error') for r in rows),'Selected operational test failed')
        out['reports'][name]={'all_report_cases':len(allcases),'selected_cases':len(rows),'groups':groups,'cases':rows}
    pg=out['reports']['postgresql-tests/postgresql-recovery-ci-results.xml']['groups']
    require(pg['postgresql_actual_rehearsal']['passed']==1 and pg['postgresql_safety_cases']['passed']==23,'Unexpected PostgreSQL evidence')
    require(out['reports']['browser-tests/browser-results.xml']['groups']['browser_controlled_worker_replacement']['passed']==3,'Unexpected worker evidence')
    require(out['reports']['windows-local-tests/windows-local-results.xml']['groups']['native_windows_owned_shutdown']['passed']==2,'Unexpected Windows evidence')
    out['scope']='Reanalysis of retained CI evidence, not a rerun. Suites overlap. JUnit durations include fixture/assertion overhead and are not RTO/RPO or business latency. No production/cutover/abrupt-crash acceptance.'
    return out
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--evidence-root',type=Path,required=True);p.add_argument('--output',type=Path,required=True);a=p.parse_args()
    result=audit(a.evidence_root)
    with a.output.open('x',encoding='utf-8',newline='\n') as f:json.dump(result,f,indent=2,ensure_ascii=False);f.write('\n')
    print(json.dumps({p:r['groups'] for p,r in result['reports'].items()},ensure_ascii=False))
