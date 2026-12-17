"""Offline integrity check for this frozen NEXUS answer trace; no inference/network."""
from pathlib import Path
import argparse,copy,hashlib,json
if not __debug__: raise SystemExit('Assertion checks must be enabled')
def sha(raw):return hashlib.sha256(raw).hexdigest()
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

def main():
 global protocol
 parser=argparse.ArgumentParser(description=__doc__);parser.add_argument('--evidence',type=Path,default=Path(__file__).resolve().parent);args=parser.parse_args();root=args.evidence.resolve()
 validation=json.loads((root/'validation.json').read_text(encoding='utf-8'))
 for rel,h in validation['files_sha256'].items():assert sha((root/rel).read_bytes())==h
 for rel,h in validation['frozen_files_sha256'].items():assert sha((root/'frozen-protocol'/rel).read_bytes())==h
 protocol=json.loads((root/'frozen-protocol/protocol.json').read_text(encoding='utf-8'));cases=json.loads((root/'frozen-protocol/cases.json').read_text(encoding='utf-8'));byid={c['id']:c for c in cases};checked=0
 for mode in ['fixture','actual']:
  folder=root/mode;report=json.loads((folder/'report.json').read_text(encoding='utf-8'))
  for row in report['cases']:
   call=next(c for c in report['provider_calls'] if c['case']==row['id'])
   validate_binding(byid[row['id']],call,row,(folder/call['request_body']).read_bytes(),(folder/call['response_body']).read_bytes(),(folder/row['api_result']).read_bytes());checked+=1
 folder=root/'actual';report=json.loads((folder/'report.json').read_text(encoding='utf-8'));call=report['provider_calls'][0];row=report['cases'][0]
 request=(folder/call['request_body']).read_bytes();response=(folder/call['response_body']).read_bytes();api=(folder/row['api_result']).read_bytes();wrong=(folder/report['provider_calls'][1]['request_body']).read_bytes()
 rejected=[]
 for name,request_bytes,changed_call,changed_row in [('tampered_request_bytes',request+b'\n',call,row),('wrong_case_prompt_with_rebound_request_hash',wrong,{**call,'request_sha256':sha(wrong)},row),('changed_answer',request,call,{**row,'answer':row['answer']+' altered'})]:
  try:validate_binding(byid[row['id']],changed_call,changed_row,request_bytes,response,api)
  except AssertionError:rejected.append(name)
  else:raise RuntimeError('Negative binding control accepted')
 print(json.dumps({'trace_bindings_verified':checked,'negative_controls_rejected':rejected,'quality_accepted':False}))
if __name__=='__main__':main()
