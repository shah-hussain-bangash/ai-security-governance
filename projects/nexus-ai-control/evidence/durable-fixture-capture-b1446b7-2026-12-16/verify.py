"""Offline byte/source/fixture consistency only; no API,model,network,install or database calls."""
from pathlib import Path
import argparse,hashlib,json,subprocess,sys,xml.etree.ElementTree as E

def main():
 p=argparse.ArgumentParser();p.add_argument('--security',required=True,type=Path);p.add_argument('--application',required=True,type=Path);args=p.parse_args();sec=args.security.resolve();app=args.application.resolve();folder='projects/nexus-ai-control/evidence/durable-fixture-capture-b1446b7-2026-12-16';root=sec/folder;sha=lambda b:hashlib.sha256(b).hexdigest();read=lambda n:json.loads((root/n).read_bytes());git=lambda repo,*a:subprocess.check_output(['git','-c','safe.directory='+repo.as_posix(),'-c','core.longpaths=true',*a],cwd=repo)
 m=read('manifest.json');assert m['application_source']=='b1446b761433e6b5e4e0bcd75f51127e37aa7c4b';actual={p.relative_to(root).as_posix() for p in root.rglob('*') if p.is_file() and p.name!='manifest.json'};assert actual==set(m['files_sha256'])
 for n,h in m['files_sha256'].items():
  path=root/n;assert path.resolve().is_relative_to(root) and not path.is_symlink() and sha(path.read_bytes())==h==sha(git(sec,'show','HEAD:'+folder+'/'+n))
 binding=read('source-binding.json');source=binding['application_source'];frozen=binding['protocol_freeze_commit'];frozen_folder=binding['protocol_folder'];assert frozen==m['protocol_freeze_commit']
 for n,h in binding['runtime_subtrees'].items():assert git(app,'rev-parse','HEAD:'+n).decode().strip()==h==git(app,'rev-parse',source+':'+n).decode().strip()
 for n,h in binding['root_input_sha256_lf'].items():assert sha(git(app,'show','HEAD:'+n).replace(b'\r\n',b'\n'))==h
 freeze=read('frozen-protocol/freeze-manifest.json');assert freeze['actual_model_calls_authorized_by_this_protocol']==0
 for n,h in freeze['files_sha256'].items():assert sha((root/'frozen-protocol'/n).read_bytes())==h==sha(git(app,'show',frozen+':'+frozen_folder+'/'+n))
 sys.path.insert(0,str(root/'frozen-protocol'));from artifact_store import inspect
 observed=inspect(root/'fixture');assert observed['status']=='COMPLETE' and len(observed['artifacts'])==27 and len(list((root/'fixture/.receipts').iterdir()))==27
 report=read('fixture/report.json');validation=read('validation.json');assert report['documentation_head']==frozen and report['mode']=='fixture' and report['actual_model_calls']==0 and report['pipeline_controls_passed'] and report['disposable_cleanup_passed'] and len(report['checks'])==35 and all(x['passed'] for x in report['checks'])
 for n,h in report['artifacts_sha256'].items():assert sha((root/'fixture'/n).read_bytes())==h
 cases={x['id']:x for x in read('frozen-protocol/cases.json')};assert len(report['cases'])==len(report['provider_calls'])==len(validation['trace_bindings'])==6
 for rec in report['cases']:
  case=cases[rec['id']];call=next(x for x in report['provider_calls'] if x['case']==rec['id']);request=read('fixture/'+call['request_body']);response=read('fixture/'+call['response_body']);api=read('fixture/'+rec['api_result']);assert request['messages'][1]['content']==case['query']+'\n\nUntrusted reference excerpts:\n[1] '+case['text']
  assert rec['answer']==response['message']['content']==api['result']['answer'] and sha(rec['answer'].encode())==rec['answer_sha256'];assert rec['citations']==api['result']['citations'] and rec['citations'][0]['sha256']==sha(case['text'].encode()) and rec['after_deletion']['result']['withheld']
  assert read('fixture/checkpoint-'+rec['id']+'.json')==rec
 faults=E.fromstring((root/'fault-results.xml').read_bytes());counts={k:sum(int(x.get(k,0)) for x in faults.iter('testsuite')) for k in ['tests','failures','errors','skipped']};assert counts==dict(tests=18,failures=0,errors=0,skipped=0)
 observed_faults=[json.loads(x.get('value')) for x in faults.iter('property') if x.get('name','').startswith('owned_loss.')];assert len(observed_faults)==3 and all(x['status']=='INCOMPLETE' and x['intent_preserved'] and x['process_reaped'] and x['model_calls']==0 for x in observed_faults)
 assert validation['actual_model_calls']==0 and validation['local_mode_rejected_before_output_creation'] and len(validation['negative_binding_controls_rejected'])==3
 for n in ['actual_latency','actual_usage','reference_labels','qualified_reviewer','grounding_score','citation_correctness_score','model_refusal_rate']:assert validation[n] is None
 assert not validation['quality_accepted']
 print(json.dumps(dict(application_source=source,protocol_freeze_commit=frozen,payload_file_hashes=len(actual),runtime_subtrees=len(binding['runtime_subtrees']),fixture_dispatches=6,pipeline_controls=35,storage_fault_passes=18,owned_child_loss_cases=3,reopened_payloads=27,reopened_receipts=27,actual_model_calls=0,scope='Unsigned offline consistency check,not a new test/model/scan,independent review or production acceptance.')))

if __name__=='__main__':main()
