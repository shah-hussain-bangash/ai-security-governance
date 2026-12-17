from pathlib import Path
import importlib.metadata,json,platform,sqlite3,sys
r=Path(__file__).resolve().parents[1];p=r/'work/opa-http-7309990-20261217';result=json.loads((p/'run.json').read_bytes());assert result['counts']==dict(tests=3,failures=0,errors=0,skipped=0) and len(result['processes'])==3 and all(x['owned_direct_process_exited'] for x in result['processes']);rows=[]
def read(path,sql):
 with sqlite3.connect(path.as_uri()+'?mode=ro',uri=True) as db:
  db.row_factory=sqlite3.Row;return [dict(x) for x in db.execute(sql)]
for directory in sorted((p/'fixtures').iterdir()):
 if not directory.is_dir():continue
 db=directory/'control.db'
 if not db.is_file():continue
 actions=read(db,'SELECT id,decision,status,attempts,envelope,payload_hash,policy_version,verification FROM actions');assert len(actions)==1
 for x in actions:x['envelope']=json.loads(x['envelope']);x['verification']=json.loads(x['verification'])
 approvals=read(db,'SELECT action_id,status,payload_hash,approver_id,policy_version FROM approvals');audits=read(db,'SELECT event,actor,action_id,detail FROM audit_events WHERE action_id IS NOT NULL ORDER BY created,id')
 for x in audits:x['detail']=json.loads(x['detail'])
 rows.append(dict(decision=actions[0]['decision'],actions=actions,approvals=approvals,audits=audits))
assert {x['decision'] for x in rows}=={'allow','require_approval','deny'}
(p/'selected-synthetic-rows.json').write_bytes((json.dumps(dict(application_source=result['application_source'],cases=rows,scope='Read-only selected persisted synthetic intent/approval/audit rows after original optional policy HTTP tests;no full databases,sessions,passwords or credentials.'),indent=2)+'\n').encode())
env=dict(python=sys.version,platform=platform.platform(),sqlite=sqlite3.sqlite_version,packages={k:importlib.metadata.version(k) for k in ['fastapi','starlette','SQLAlchemy','httpx','pytest']},scope='Existing prepared runtime;no package upgrade.')
(p/'environment.json').write_bytes((json.dumps(env,indent=2)+'\n').encode());print(json.dumps(dict(cases=len(rows),all_owned_opa_processes_exited=True,python=platform.python_version(),packages=env['packages'])))
