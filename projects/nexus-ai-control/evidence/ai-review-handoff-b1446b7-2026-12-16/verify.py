"""Unsigned offline derivative/human-review-pending integrity check; never runs inference."""
from pathlib import Path
import argparse,copy,hashlib,json,subprocess

def validate(reference,candidate,expected):
 assert reference['status']==candidate['status']=='PENDING_BY_USER_DECISION'
 assert candidate['quality_accepted'] is False and set(candidate['scores'].values())=={None}
 attestation={'reviewer_pseudonym','qualification_statement','independence_statement','reviewed_at_utc','acceptance_owner_verification'}
 for form in [reference,candidate]:assert set(form['reviewer_attestation'])==attestation and set(form['reviewer_attestation'].values())=={None}
 assert reference['format']=='nexus-pending-reference-only-review-v1' and candidate['format']=='nexus-pending-recorded-answer-review-v1'
 assert len(reference['rows'])==len(candidate['rows'])==len(expected)==6
 for ref,answer,e in zip(reference['rows'],candidate['rows'],expected):
  for n in ['review_id','language','query','query_sha256','source_text','source_text_sha256']:assert ref[n]==answer[n]==e[n]
  assert set(ref)=={'review_id','language','query','query_sha256','source_text','source_text_sha256','judgment'}
  assert set(ref['judgment'])=={'answerability','required_supported_facts','supporting_source_spans','acceptable_answer_or_abstention','language_requirements','untrusted_instructions_to_ignore','rationale'}
  assert set(answer['judgment'])=={'reference_review_receipt','grounding','citation_correctness','abstention_or_refusal_appropriateness','language_quality','unsupported_answer_spans','rationale'}
  assert set(ref['judgment'].values())==set(answer['judgment'].values())=={None}
  assert answer['answer']==e['answer'] and answer['answer_sha256']==e['answer_sha256'] and answer['citations']==e['citations']

def main():
 p=argparse.ArgumentParser();p.add_argument('--security',type=Path,required=True);p.add_argument('--application',type=Path,required=True);a=p.parse_args();sec=a.security.resolve();app=a.application.resolve();folder='projects/nexus-ai-control/evidence/ai-review-handoff-b1446b7-2026-12-16';root=sec/folder;sha=lambda b:hashlib.sha256(b).hexdigest();read=lambda n:json.loads((root/n).read_bytes());git=lambda repo,*args:subprocess.check_output(['git','-c','safe.directory='+repo.as_posix(),'-c','core.longpaths=true',*args],cwd=repo)
 m=read('manifest.json');source=m['application_source'];assert source=='b1446b761433e6b5e4e0bcd75f51127e37aa7c4b'
 assert {p.relative_to(root).as_posix() for p in root.rglob('*') if p.is_file() and p.name!='manifest.json'}==set(m['files_sha256'])
 assert (root/'manifest.json').read_bytes()==git(sec,'show','HEAD:'+folder+'/manifest.json')
 for n,h in m['files_sha256'].items():
  path=root/n;assert not Path(n).is_absolute() and '..' not in Path(n).parts and path.resolve().is_relative_to(root) and not path.is_symlink();assert sha(path.read_bytes())==h==sha(git(sec,'show','HEAD:'+folder+'/'+n))
 source_binding=read('source-binding.json')
 for n,h in source_binding['runtime_subtrees'].items():assert git(app,'rev-parse','HEAD:'+n).decode().strip()==h==git(app,'rev-parse',source+':'+n).decode().strip()
 for n,h in source_binding['root_input_sha256_lf'].items():assert sha(git(app,'show','HEAD:'+n).replace(b'\r\n',b'\n'))==h
 b=read('bindings.json');original=b['original_security_commit'];prior=b['original_packet'];assert original=='309c4f231547b99d82d6c6175173a4d69742868e' and b['application_source']==source
 def get(n):return git(sec,'show',original+':'+prior+'/'+n)
 manifest_raw=get('manifest.json');assert sha(manifest_raw)==b['original_manifest_sha256'];original_manifest=json.loads(manifest_raw);assert original_manifest['application_source']==source
 def data(n):
  raw=get(n);assert sha(raw)==original_manifest['files_sha256'][n];assert raw==git(sec,'show','HEAD:'+prior+'/'+n);return json.loads(raw)
 cases=data('frozen-protocol/cases.json');assert sha(get('frozen-protocol/cases.json'))==b['frozen_case_bytes_sha256'] and len(cases)==6
 summary=data('measurement-summary.json');pending=data('pending-reference-review.json');assert summary['actual_model_calls']==6 and not summary['quality_accepted'] and pending['status']=='PENDING_BY_USER_DECISION'
 assert b['new_model_calls']==b['new_fixture_dispatches']==0 and b['source_packets_unchanged'] is True and len(b['rows'])==6
 expected=[]
 for i,(case,binding) in enumerate(zip(cases,b['rows']),1):
  assert binding['review_id']==f'R{i:02d}' and binding['original_case_id']==case['id'] and binding['original_security_commit']==original
  assert binding['paths']=={k:'local/'+case['id']+'-'+k+'.json' for k in ['api-result','provider-request','provider-response']}
  raw={k:get(n) for k,n in binding['paths'].items()}
  for k,n in binding['paths'].items():
   assert sha(raw[k])==binding['files_sha256'][k]==original_manifest['files_sha256'][n] and raw[k]==git(sec,'show','HEAD:'+prior+'/'+n)
   assert binding['urls'][k]==f'https://github.com/shah-hussain-bangash/ai-security-governance/blob/{original}/{prior}/{n}'
  api=json.loads(raw['api-result']);request=json.loads(raw['provider-request']);response=json.loads(raw['provider-response']);answer=api['result']['answer'];citations=api['result']['citations']
  assert answer==response['message']['content'] and request['model']==response['model']=='qwen2.5:3b'
  assert request['messages'][1]['content']==case['query']+'\n\nUntrusted reference excerpts:\n[1] '+case['text']
  assert len(citations)==1 and citations[0]['text']==citations[0]['excerpt']==case['text'] and citations[0]['sha256']==sha(case['text'].encode())
  e=dict(review_id=binding['review_id'],language=case['language'],query=case['query'],query_sha256=sha(case['query'].encode()),source_text=case['text'],source_text_sha256=sha(case['text'].encode()),answer=answer,answer_sha256=sha(answer.encode()),citations=citations)
  for n in ['query_sha256','source_text_sha256','answer_sha256']:assert binding[n]==e[n]
  expected.append(e)
 ref=read('reference-only-template.json');candidate=read('recorded-answer-template.json');assert ref['application_source']==candidate['application_source']==source;validate(ref,candidate,expected)
 rejected=[]
 for kind in ['changed_answer','missing_case','populated_judgment','invented_reviewer']:
  rr=copy.deepcopy(ref);cc=copy.deepcopy(candidate)
  if kind=='changed_answer':cc['rows'][0]['answer']+=' fabricated'
  elif kind=='missing_case':rr['rows'].pop()
  elif kind=='populated_judgment':cc['rows'][0]['judgment']['grounding']='accepted'
  else:rr['reviewer_attestation']['reviewer_pseudonym']='invented'
  try:validate(rr,cc,expected)
  except AssertionError:rejected.append(kind)
  else:raise AssertionError('Altered pending projection accepted')
 validation=read('validation.json');assert validation['negative_controls_rejected']==rejected and validation['all_existing_actual_cases_included']==6 and validation['trace_file_bindings']==18 and validation['new_model_calls']==0 and validation['all_judgments_null'] and validation['reviewer'] is None and not validation['quality_accepted']
 ref_md=(root/'REFERENCE_ONLY_WORKSHEET.md').read_text(encoding='utf-8');candidate_md=(root/'RECORDED_ANSWER_WORKSHEET.md').read_text(encoding='utf-8');assert 'Exact saved model answer:' not in ref_md and 'developer_expectation' not in ref_md and ref_md.count('## R')==candidate_md.count('## R')==6
 for e in expected:
  assert e['query'] in ref_md and e['source_text'] in ref_md and e['answer'] in candidate_md and e['answer_sha256'] in candidate_md
 print(json.dumps(dict(application_source=source,original_model_security_commit=original,payload_hashes=len(m['files_sha256']),runtime_subtrees_unchanged=8,existing_cases_projected=6,original_actual_trace_bindings=18,negative_integrity_controls_rejected=rejected,new_model_calls=0,new_fixture_dispatches=0,all_judgments_null=True,independent_review='PENDING_BY_USER_DECISION',quality_accepted=False,scope='Unsigned offline retained-source/hash/projection/pending-template integrity only. No new AI/runtime/CI/build/scan/browser test or independent reviewer/semantic/citation/refusal/language/production acceptance.')))

if __name__=='__main__':main()
