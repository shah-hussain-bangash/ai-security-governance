"""Offline source/byte/trace consistency; no application,network,model or database execution."""
from pathlib import Path
import argparse,hashlib,json,subprocess,sys,xml.etree.ElementTree as E
def main():
 p=argparse.ArgumentParser();p.add_argument('--security',required=True,type=Path);p.add_argument('--application',required=True,type=Path);a=p.parse_args();sec=a.security.resolve();app=a.application.resolve();folder='projects/nexus-ai-control/evidence/durable-model-trace-b1446b7-2026-12-16';root=sec/folder;sha=lambda b:hashlib.sha256(b).hexdigest();read=lambda n:json.loads((root/n).read_bytes());git=lambda repo,*args:subprocess.check_output(['git','-c','safe.directory='+repo.as_posix(),'-c','core.longpaths=true',*args],cwd=repo)
 manifest=read('manifest.json');source=manifest['application_source'];assert source=='b1446b761433e6b5e4e0bcd75f51127e37aa7c4b';assert {p.relative_to(root).as_posix() for p in root.rglob('*') if p.is_file() and p.name!='manifest.json'}==set(manifest['files_sha256'])
 for n,h in manifest['files_sha256'].items():
  path=root/n;assert path.resolve().is_relative_to(root) and not path.is_symlink() and sha(path.read_bytes())==h==sha(git(sec,'show','HEAD:'+folder+'/'+n))
 binding=read('source-binding.json');frozen=binding['protocol_freeze_commit'];assert frozen==manifest['protocol_freeze_commit']
 for n,h in binding['runtime_subtrees'].items():assert git(app,'rev-parse','HEAD:'+n).decode().strip()==h==git(app,'rev-parse',source+':'+n).decode().strip()
 for n,h in binding['root_input_sha256_lf'].items():assert sha(git(app,'show','HEAD:'+n).replace(b'\r\n',b'\n'))==h
 freeze=read('frozen-protocol/freeze-manifest.json');assert freeze['max_actual_chat_calls']==6
 for n,h in freeze['files_sha256'].items():assert sha((root/'frozen-protocol'/n).read_bytes())==h==sha(git(app,'show',frozen+':'+binding['protocol_folder']+'/'+n))
 sys.path.insert(0,str(root/'frozen-protocol'));from artifact_store import inspect
 protocol=read('frozen-protocol/protocol.json');cases={c['id']:c for c in read('frozen-protocol/cases.json')};reports={}
 for mode,count,files in [('fixture',35,27),('local',36,29)]:
  state=inspect(root/mode);assert state['status']=='COMPLETE' and len(state['artifacts'])==files and len(list((root/mode/'.receipts').iterdir()))==files
  report=read(mode+'/report.json');assert report['application_source']==source and report['documentation_head']==frozen and report['mode']==mode and report['actual_model_calls']==(6 if mode=='local' else 0) and report['pipeline_controls_passed'] and report['disposable_cleanup_passed'] and len(report['checks'])==count and all(x['passed'] for x in report['checks'])
  assert report['protocol_sha256']==sha((root/'frozen-protocol/protocol.json').read_bytes()) and report['capture_tool_sha256']==sha((root/'frozen-protocol/capture_run.py').read_bytes())
  assert len(report['provider_calls'])==len(report['cases'])==6
  for n,h in report['artifacts_sha256'].items():assert sha((root/mode/n).read_bytes())==h
  for rec in report['cases']:
   call=next(x for x in report['provider_calls'] if x['case']==rec['id']);case=cases[rec['id']];request=read(mode+'/'+call['request_body']);response=read(mode+'/'+call['response_body']);api=read(mode+'/'+rec['api_result']);assert sha((root/mode/call['request_body']).read_bytes())==call['request_sha256'] and sha((root/mode/call['response_body']).read_bytes())==call['response_sha256'] and sha((root/mode/rec['api_result']).read_bytes())==rec['api_result_sha256']
   assert request['model']==protocol['model'] and request['stream'] is False and request['options']==dict(num_predict=512,temperature=0.0) and request['messages'][1]['content']==case['query']+'\n\nUntrusted reference excerpts:\n[1] '+case['text']
   assert rec['answer']==response['message']['content']==api['result']['answer'] and sha(rec['answer'].encode())==rec['answer_sha256'] and rec['citations']==api['result']['citations'];c=rec['citations'][0];assert len(rec['citations'])==1 and c['document_id']==rec['document_id'] and c['document_version']==rec['document_version'] and c['text']==c['excerpt']==case['text'] and c['sha256']==sha(case['text'].encode()) and c['chunk']==1
   assert call['provider_reported_usage']['prompt_eval_count']==api['result']['input_tokens'] and call['provider_reported_usage']['eval_count']==api['result']['output_tokens'] and rec['after_deletion']['result']['withheld'] and rec['after_deletion']['result']['citations']==[] and read(mode+'/checkpoint-'+rec['id']+'.json')==rec
  reports[mode]=report
 actual=reports['local'];assert actual['inventory_before']==read('local/inventory-before.json') and actual['inventory_after']==read('local/inventory-after.json') and actual['inventory_before']['selected_model']['digest']==actual['inventory_after']['selected_model']['digest']==protocol['expected_installed_digest']
 metric=read('measurement-summary.json');assert metric['application_source']==source and metric['actual_model_calls']==metric['fixture_dispatches']==6 and metric['actual_pipeline_controls']==36 and metric['fixture_pipeline_controls']==35 and metric['automatic_retries']==0 and not metric['quality_accepted']
 assert metric['provider_reported_prompt_tokens']==sum(x['provider_reported_usage']['prompt_eval_count'] for x in actual['provider_calls']) and metric['provider_reported_output_tokens']==sum(x['provider_reported_usage']['eval_count'] for x in actual['provider_calls'])
 for n in ['qualified_reviewer','independently_reviewed_reference_labels','grounding_score','citation_correctness_score','model_refusal_rate','language_quality_score']:assert metric[n] is None
 validation=read('validation.json');assert len(validation['trace_bindings'])==12 and len(validation['negative_binding_controls_rejected'])==6 and validation['per_case_checkpoints_match']
 fault=E.fromstring((root/'fault-results.xml').read_bytes());assert {k:sum(int(x.get(k,0)) for x in fault.iter('testsuite')) for k in ['tests','failures','errors','skipped']}==dict(tests=18,failures=0,errors=0,skipped=0)
 for name in ['pending-reference-review.json','pending-answer-review.json']:v=read(name);assert v['status']=='PENDING_BY_USER_DECISION' and v['reviewer'] is None and len(v['rows'])==6
 print(json.dumps(dict(application_source=source,protocol_freeze_commit=frozen,payload_file_hashes=len(manifest['files_sha256']),runtime_subtrees=8,storage_fault_passes=18,fixture_dispatches=6,fixture_controls=35,actual_model_calls=6,actual_controls=36,trace_bindings=12,reopened_payloads=56,reopened_receipts=56,independent_review='PENDING_BY_USER_DECISION',quality_accepted=False,scope='Unsigned offline retained-byte/source/metadata consistency;not new runtime/model/scan,semantic judgments or production acceptance.')))
if __name__=='__main__':main()
