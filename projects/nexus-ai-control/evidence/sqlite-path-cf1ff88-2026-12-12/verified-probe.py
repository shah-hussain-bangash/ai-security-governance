"""Benign SQL preparation observation, not vulnerability reproduction/applicability acceptance."""
from collections import Counter
from contextlib import closing
import copy,json,sqlite3,sqlite3.dbapi2,sys,threading
import pytest
from conftest import ctx
from test_business_reference import reference
from test_flagship_purchase_workflow import test_flagship_purchase_authorized_evidence_review_and_reopened_reconciliation as ordinary_workflow
from nexus.backup import backup,inspect_backup
from nexus.db import Action,Approval,Audit


@pytest.fixture(autouse=True)
def sqlite_observer(monkeypatch,record_testsuite_property):
    original=sqlite3.connect;phase=['application'];lock=threading.Lock();buckets={name:{'connections':0,'actions':Counter(),'tables':Counter(),'functions':Counter(),'features':Counter()} for name in ['application','positive_control']}
    names={sqlite3.SQLITE_READ:'READ',sqlite3.SQLITE_INSERT:'INSERT',sqlite3.SQLITE_UPDATE:'UPDATE',sqlite3.SQLITE_DELETE:'DELETE',sqlite3.SQLITE_PRAGMA:'PRAGMA',sqlite3.SQLITE_FUNCTION:'FUNCTION',sqlite3.SQLITE_CREATE_VTABLE:'CREATE_VTABLE',sqlite3.SQLITE_DROP_VTABLE:'DROP_VTABLE',sqlite3.SQLITE_TRANSACTION:'TRANSACTION'}
    def connect(*args,**kwargs):
        connection=original(*args,**kwargs);bucket=buckets[phase[0]]
        with lock:bucket['connections']+=1
        def observe(action,arg1,arg2,database,trigger):
            with lock:
                bucket['actions'][names.get(action,'OTHER')]+=1
                if action in [sqlite3.SQLITE_READ,sqlite3.SQLITE_INSERT,sqlite3.SQLITE_UPDATE,sqlite3.SQLITE_DELETE] and arg1:bucket['tables'][arg1]+=1
                if action==sqlite3.SQLITE_FUNCTION and arg2:
                    name=arg2.lower();bucket['functions'][name]+=1
                    if name.startswith('fts'):bucket['features']['fts_named_sql_function']+=1
                    if 'changeset' in name or 'session' in name:bucket['features']['session_named_sql_function']+=1
                    if name=='load_extension':bucket['features']['load_extension_sql_function']+=1
                if action==sqlite3.SQLITE_CREATE_VTABLE and (arg2 or '').lower().startswith('fts'):bucket['features']['fts_virtual_table_creation']+=1
            return sqlite3.SQLITE_OK
        connection.set_authorizer(observe);return connection
    monkeypatch.setattr(sqlite3,'connect',connect);monkeypatch.setattr(sqlite3.dbapi2,'connect',connect)
    state={'buckets':buckets,'phase':phase}
    yield state
    with lock:snapshot=copy.deepcopy(buckets)
    record_testsuite_property('sqlite_path.observation',json.dumps({'python':sys.version.split()[0],'sqlite_version':sqlite3.sqlite_version,'buckets':snapshot,'scope':'Host Python DB-API authorizer callbacks installed before disposable fixture creation and returning SQLITE_OK for every operation. Counts describe SQL preparation authorization events, not executions or C-function coverage; statement caching applies. Table/function identifiers only: no SQL text, parameters, document content, paths or credentials retained. Fixture initialization/test body/teardown included. Not the assessed image, exploitability, native changeset-C-API coverage or risk acceptance.'},sort_keys=True))


def test_benign_procurement_reconciliation_sql_path(ctx,reference,monkeypatch,sqlite_observer,record_testsuite_property):
    sqlite_observer['phase'][0]='positive_control'
    with closing(sqlite3.connect(':memory:')) as control:
        control.execute('CREATE VIRTUAL TABLE observation_only USING fts5(body)')
    assert sqlite_observer['buckets']['positive_control']['features']['fts_virtual_table_creation']>0
    sqlite_observer['phase'][0]='application'
    ordinary_workflow(ctx,reference,monkeypatch,record_testsuite_property)
    observed=sqlite_observer['buckets']['application']
    assert observed['connections']>0 and {Action.__tablename__,Approval.__tablename__,Audit.__tablename__,'operations','synthetic_purchases'}<=set(observed['tables'])
    assert not observed['features']
    record_testsuite_property('sqlite_path.business_scope','Existing API/MockTransport reference workflow; authorized lexical retrieval, independent approval, committed synthetic purchase/lost response and component reopen/GET reconciliation. Original stored-effect/audit assertions execute. Synchronous in-process worker, no browser/OS-worker/network/production or vulnerability trigger.')


def test_benign_owned_backup_inspection_sql_path(ctx,tmp_path,sqlite_observer,record_testsuite_property):
    result=backup(ctx['settings'],tmp_path/'owned-snapshot',quiesced=True)
    assert result['kind']=='sqlite'
    checked=inspect_backup(tmp_path/'owned-snapshot')
    assert checked['checksums_valid'] and checked['sqlite_integrity_valid']
    observed=sqlite_observer['buckets']['application'];assert observed['connections']>0 and observed['actions']['PRAGMA']>0 and not observed['features']
    record_testsuite_property('sqlite_path.operator_scope','Owned synthetic SQLite snapshot and ordinary inspection only. Not a malformed file, active-state restore, encrypted-key custody, deployment recovery, RPO/RTO or assessed-image execution. SQLite integrity/backup C internals are outside authorizer coverage.')
