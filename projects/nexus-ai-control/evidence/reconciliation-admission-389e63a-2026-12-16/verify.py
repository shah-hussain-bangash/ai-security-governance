"""Offline consistency checks only; no application, SQL, network or model execution."""
from pathlib import Path
from collections import Counter
import argparse,hashlib,json,subprocess,xml.etree.ElementTree as E
p=argparse.ArgumentParser();p.add_argument('--application-checkout',type=Path);a=p.parse_args();r=Path(__file__).resolve().parent;sha=lambda b:hashlib.sha256(b).hexdigest()
m=json.loads((r/'manifest.json').read_bytes());assert m['application_source']=='389e63ae15800f92ec19ced5c36a725ebc5514cb'
for n,h in m['files_sha256'].items():assert sha((r/n).read_bytes())==h,n
f=json.loads((r/'protocol/freeze-manifest.json').read_bytes())
for n,h in f['files_sha256'].items():assert sha((r/'protocol'/n).read_bytes())==h,n
plan=json.loads((r/'protocol/protocol.json').read_bytes());run=json.loads((r/'run.json').read_bytes());rows=json.loads((r/'selected-synthetic-rows.json').read_bytes());xml=E.parse(r/'results.xml')
assert run['application_source']==rows['application_source']==plan['application_source']==m['application_source'] and run['freeze_commit']==m['freeze_commit']
counts={k:sum(int(s.get(k,0)) for s in xml.iter('testsuite')) for k in ['tests','failures','errors','skipped']};assert counts==run['counts']==dict(tests=2,failures=0,errors=0,skipped=0)
properties={x.get('name'):json.loads(x.get('value')) for x in xml.iter('property') if x.get('name','').startswith('reconciliation_admission.')};assert properties==run['measurements'] and len(properties)==2
assert len(rows['cases'])==2 and {x['case'] for x in rows['cases']}=={'receipt','unavailable'}
for c in rows['cases']:
    assert c['sqlite_journal_mode']=='wal' and len(c['actions'])==len(c['approvals'])==2 and len(c['receiver_purchases'])==len(c['receiver_operations'])==1
    first=next(x for x in c['actions'] if x['idem_key']=='contention-initial-0001');following=next(x for x in c['actions'] if x['idem_key']=='contention-follower-0001')
    assert first['status']=='verified' and first['attempts']==1 and following['status']=='awaiting_approval' and following['attempts']==0
    for row in c['actions']:
        assert sha(json.dumps(row['envelope'],sort_keys=True,separators=(',',':'),ensure_ascii=True).encode())==row['payload_hash']
    approved=next(x for x in c['approvals'] if x['action_id']==first['id']);pending=next(x for x in c['approvals'] if x['action_id']==following['id'])
    assert approved['status']=='approved' and approved['approver_id']!=first['requester_id'] and approved['payload_hash']==first['payload_hash'] and pending['status']=='pending' and pending['payload_hash']==following['payload_hash']
    purchase=c['receiver_purchases'][0];operation=c['receiver_operations'][0];receipt=first['verification']['result']
    assert first['verification']['reconciled'] is True and receipt==operation['result']['result']
    assert purchase['operation']==operation['operation']==first['id'] and purchase['external_ref']==first['external_ref']==receipt['external_ref']
    assert purchase['arguments']==first['envelope']['arguments'] and all(receipt[k]==v for k,v in purchase['arguments'].items())
    events=Counter(x['event'] for x in c['audits'] if x['action_id']==first['id']);assert events['approval.approved']==events['execution.started']==events['execution.outcome_unknown']==events['execution.reconciled']==1
    assert not any(x['event']=='execution.started' for x in c['audits'] if x['action_id']==following['id'])
    report=properties['reconciliation_admission.'+c['case']];assert report['original_audit_counts']==dict(events) and report['receiver_purchases']==report['receiver_operations']==report['original_claims']==1 and report['follower_claims']==0
    assert report['first_reconcile_http_status']==(200 if c['case']=='receipt' else 503) and report['following_http_status']==202
    assert report['transport_counts']=={'POST':1,'GET':1 if c['case']=='receipt' else 2}
    assert report['measurement_ms']['admission_sql']>=250 and report['hold_after_sql_entry_minimum_seconds']==.25
cleanup=json.loads((r/'cleanup.json').read_text(encoding='utf-8-sig'));assert cleanup['removed'] and cleanup['reparse_points']==0 and cleanup['files']==10
source_checked=False
if a.application_checkout:
    app=a.application_checkout.resolve()
    def git(*args):return subprocess.check_output(['git','-c','safe.directory='+app.as_posix(),*args],cwd=app)
    binding=plan['source_binding']
    for n,h in binding['runtime_subtrees'].items():assert git('rev-parse','HEAD:'+n).decode().strip()==h
    for n,h in binding['files_sha256_lf'].items():assert sha(git('show','HEAD:'+n).replace(b'\r\n',b'\n'))==h
    for n in ['test_reconciliation_admission_contention.py','protocol.json','freeze-manifest.json','README.md','.gitattributes']:
        assert git('show',m['freeze_commit']+':'+m['protocol_folder']+'/'+n)==(r/'protocol'/n).read_bytes()
    source_checked=True
print(json.dumps(dict(application_source=m['application_source'],payload_hashes=len(m['files_sha256']),tests=2,failures=0,errors=0,skips=0,stored_purchase_per_case=1,stored_claim_per_case=1,follower_claims=0,source_binding_checked=source_checked,production_acceptance=False)))
