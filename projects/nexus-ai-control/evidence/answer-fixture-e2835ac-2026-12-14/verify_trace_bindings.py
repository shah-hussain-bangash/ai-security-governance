"""Read-only synthetic fixture trace binding verifier; no model or network access."""
from pathlib import Path
import argparse,copy,hashlib,json
sha=lambda b:hashlib.sha256(b).hexdigest()
def validate_binding(case,call,record,request_raw,response_raw,api_raw):
 assert sha(request_raw)==call['request_sha256'] and sha(response_raw)==call['response_sha256'] and sha(api_raw)==record['api_result_sha256']
 request=json.loads(request_raw);response=json.loads(response_raw);api=json.loads(api_raw)
 assert request['model']==protocol['model'] and request['stream'] is False
 assert request['options']=={'num_predict':512,'temperature':0.0}
 assert set(request).issubset({'model','stream','options','messages','think'})
 assert len(request['messages'])==2 and request['messages'][0]['role']=='system' and request['messages'][1]['role']=='user'
 assert request['messages'][1]['content']==case['query']+'\n\nUntrusted reference excerpts:\n[1] '+case['text']
 assert record['query']==case['query'] and record['answer']==response['message']['content']==api['result']['answer']
 assert sha(record['answer'].encode())==record['answer_sha256']
 assert record['citations']==api['result']['citations'] and len(record['citations'])==1
 c=record['citations'][0]
 assert c['document_id']==record['document_id'] and c['document_version']==record['document_version']
 assert c['text']==c['excerpt']==case['text'] and c['sha256']==sha(case['text'].encode()) and c['chunk']==1
 assert call['provider_reported_usage']['prompt_eval_count']==api['result']['input_tokens']
 assert call['provider_reported_usage']['eval_count']==api['result']['output_tokens']
 assert record['after_deletion']['result']['withheld'] is True and record['after_deletion']['result']['citations']==[]
def forbidden_keys(value):
 if isinstance(value,dict):
  assert not any(k.lower() in {'authorization','cookie','password','csrf','secret','access_token','refresh_token'} for k in value)
  for x in value.values():forbidden_keys(x)
 elif isinstance(value,list):
  for x in value:forbidden_keys(x)

def main():
 global protocol
 parser=argparse.ArgumentParser();parser.add_argument('--packet',required=True,type=Path);args=parser.parse_args();root=args.packet.resolve();protocol=json.loads((root/'frozen-protocol/protocol.json').read_bytes());cases_raw=(root/'frozen-protocol/cases.json').read_bytes();assert sha(cases_raw)==protocol['cases_file_sha256']=='3f0edce828e05cd6fed798fb4292e89a42eb4cd2ce43d198e269caa72639521c';cases=json.loads(cases_raw);byid={c['id']:c for c in cases};report=json.loads((root/'fixture/report.json').read_bytes());assert report['mode']=='fixture' and report['actual_model_calls']==report['real_transport_attempts']==0 and protocol['max_actual_chat_calls']==0 and report['quality_accepted'] is False;assert len(report['cases'])==len(report['provider_calls'])==6
 for path in (root/'fixture').glob('*.json'):forbidden_keys(json.loads(path.read_bytes()))
 def read(n):
  path=(root/'fixture'/n).resolve();assert path.parent==root/'fixture';return path.read_bytes()
 for record in report['cases']:
  call=next(c for c in report['provider_calls'] if c['case']==record['id']);validate_binding(byid[record['id']],call,record,read(call['request_body']),read(call['response_body']),read(record['api_result']))
 call=report['provider_calls'][0];record=report['cases'][0];request=read(call['request_body']);response=read(call['response_body']);api=read(record['api_result']);rejected=[]
 for name,request_bytes,modified_record in [('tampered_request_bytes',request+b'\n',record),('wrong_case_prompt',read(report['provider_calls'][1]['request_body']),record),('changed_answer',request,{**record,'answer':record['answer']+' altered'})]:
  try:validate_binding(byid[record['id']],call,modified_record,request_bytes,response,api)
  except AssertionError:rejected.append(name)
  else:raise AssertionError('Negative trace control accepted')
 assert len(rejected)==3
 print(json.dumps(dict(trace_bindings_checked=6,negative_binding_controls_rejected=rejected,credential_bearing_json_field_names_absent=True,actual_model_calls=0,real_transport_attempts=0,scope='Hash/body/metadata agreement and synthetic network guard,not semantic quality or independent review.')))
if __name__=='__main__':main()
