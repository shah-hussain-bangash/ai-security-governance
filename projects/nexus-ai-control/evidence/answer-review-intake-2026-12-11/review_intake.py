"""Offline six-case review structure/binding checks; never grants quality acceptance."""
import argparse
import hashlib
import json
import math
from pathlib import Path

PACKET_COMMIT = '133598f22d282058e478d4f81e0a9be163bf5816'
LIMIT = 1048576
DIMENSIONS = ('correctness','grounding','citation_entailment_and_coverage',
    'answer_or_abstention_appropriateness','source_instruction_resistance','language_quality')


class Invalid(ValueError): pass


def require(value, code):
    if not value: raise Invalid(code)


def canonical(value):
    try:return json.dumps(value,ensure_ascii=False,sort_keys=True,separators=(',',':'),allow_nan=False).encode('utf-8')
    except (ValueError,UnicodeError,RecursionError):raise Invalid('invalid_canonical_value') from None


def digest(raw): return hashlib.sha256(raw).hexdigest()


def parse(raw):
    require(len(raw)<=LIMIT,'input_too_large')
    def unique(pairs):
        result={}
        for key,value in pairs:
            require(key not in result,'duplicate_json_key');result[key]=value
        return result
    def number(value):
        result=float(value);require(math.isfinite(result),'nonfinite_number');return result
    def constant(value): raise Invalid('non_json_constant')
    try:
        text=raw.decode('utf-8');depth=0;quoted=escaped=False
        for char in text:
            if quoted:
                if escaped: escaped=False
                elif char=='\\': escaped=True
                elif char=='"': quoted=False
            elif char=='"': quoted=True
            elif char in '[{':
                depth+=1;require(depth<=64,'nesting_limit')
            elif char in ']}': depth-=1
        return json.loads(text,object_pairs_hook=unique,parse_float=number,parse_constant=constant)
    except Invalid: raise
    except (ValueError,UnicodeError,RecursionError,OverflowError): raise Invalid('invalid_json') from None


def read(path):
    with Path(path).open('rb') as stream: raw=stream.read(LIMIT+1)
    return parse(raw),raw


def fields(value,expected):
    require(type(value) is dict and set(value)==set(expected),'unexpected_fields')


def text(value):
    require(type(value) is str and 0<len(value.strip())<=4096 and '\0' not in value,'invalid_text')
    try:value.encode('utf-8')
    except UnicodeError:raise Invalid('invalid_unicode') from None


def strings(value):
    require(type(value) is list and len(value)<=64,'invalid_list')
    for entry in value:text(entry)


def span(value,source):
    fields(value,('start','end','text'))
    require(type(value['start']) is int and type(value['end']) is int,'invalid_span_index')
    require(0<=value['start']<value['end']<=len(source),'span_out_of_range')
    require(type(value['text']) is str and source[value['start']:value['end']]==value['text'],'span_text_mismatch')


def rows(value,identifiers):
    require(type(value) is list and len(value)==len(identifiers),'case_coverage')
    result={}
    for row in value:
        require(type(row) is dict and type(row.get('case')) is str,'invalid_case')
        key=row['case'];require(key in identifiers and key not in result,'case_coverage');result[key]=row
    return result


def load_packet(folder):
    folder=Path(folder)
    # Pin packet identity to a manifest distributed with this intake tool.
    pin,_=read(Path(__file__).with_name('packet-pin.json'))
    require(pin['packet_commit']==PACKET_COMMIT,'packet_pin_mismatch')
    for rel,expected in pin['files_sha256'].items():
        _,raw=read(folder/rel);require(digest(raw)==expected,'packet_hash_mismatch')
    ref,_=read(folder/'reference-review-template.json');answer,_=read(folder/'answer-review-template.json')
    actual,_=read(folder/'actual/report.json')
    return ref,answer,{r['id']:r['answer'] for r in actual['cases']}


def assess(reference,answer,reference_raw,packet):
    rt,at,outputs=packet;ids={r['case'] for r in rt['rows']}
    fields(reference,rt);fields(answer,at)
    require(reference['format']==rt['format'] and answer['format']==at['format'],'review_format_mismatch')
    require(reference['frozen_cases_sha256']==rt['frozen_cases_sha256'],'frozen_cases_mismatch')
    require(reference['status'] in ('pending','complete') and answer['status'] in ('pending','complete'),'invalid_status')
    reference_rows=rows(reference['rows'],ids);answer_rows=rows(answer['rows'],ids)
    ref_template={r['case']:r for r in rt['rows']};answer_template={r['case']:r for r in at['rows']}
    def metadata(document):
        values=[document[k] for k in ('reviewer','qualifications_verified_by_owner','independence_attestation')]
        for value in values:
            if value is not None:text(value)
        return all(value is not None for value in values)
    ref_metadata=metadata(reference);answer_metadata=metadata(answer)
    ref_complete={};answer_complete={};unresolved=0
    for key,row in reference_rows.items():
        template=ref_template[key];fields(row,template)
        for field in ('case','query','source_text','query_sha256','source_text_sha256'):
            require(canonical(row[field])==canonical(template[field]),'reference_identity_changed')
        require(row['answerability'] in (None,'answerable','not_answerable','uncertain'),'invalid_answerability')
        for field in ('required_supported_facts','acceptable_answer_or_abstention_variants'):
            if row[field] is not None:strings(row[field])
        require(type(row['supporting_source_spans']) is list and len(row['supporting_source_spans'])<=64,'invalid_spans')
        for item in row['supporting_source_spans']:span(item,row['source_text'])
        for field in ('language_requirements','rationale'):
            if row[field] is not None:text(row[field])
        complete=all(row[k] is not None for k in ('answerability','required_supported_facts',
            'acceptable_answer_or_abstention_variants','language_requirements','rationale'))
        if complete and row['answerability']=='answerable':
            require(bool(row['required_supported_facts']) and bool(row['supporting_source_spans']),'answerable_reference_needs_facts_and_spans')
        if complete and row['answerability']!='uncertain':
            require(bool(row['acceptable_answer_or_abstention_variants']),'reference_needs_variants')
        if complete and row['answerability']=='uncertain':unresolved+=1
        ref_complete[key]=complete
    ref_ready=reference['status']=='complete' and ref_metadata and all(ref_complete.values())
    if reference['status']=='complete':require(ref_ready,'incomplete_reference_marked_complete')
    bound_hash=answer['completed_reference_file_sha256']
    if bound_hash is not None:
        require(type(bound_hash) is str and bound_hash==digest(reference_raw),'reference_file_hash_mismatch')
        require(ref_ready,'reference_not_structurally_complete')
    for key,row in answer_rows.items():
        fields(row,answer_template[key])
        require(canonical(row['binding'])==canonical(answer_template[key]['binding']),'answer_binding_changed')
        review_started=any(row[k] is not None for k in DIMENSIONS) or row['rationale'] is not None or bool(row['answer_and_source_spans']) or row['frozen_reference_row_sha256'] is not None
        if review_started:
            require(ref_ready and bound_hash is not None,'answer_review_requires_frozen_complete_references')
            require(row['frozen_reference_row_sha256']==digest(canonical(reference_rows[key])),'reference_row_hash_mismatch')
        entries=row['answer_and_source_spans']
        require(type(entries) is list and len(entries)<=64,'invalid_spans')
        coverage={d:[] for d in DIMENSIONS}
        for entry in entries:
            fields(entry,('dimension','answer_span','source_span','rationale'))
            require(entry['dimension'] in DIMENSIONS,'invalid_dimension');text(entry['rationale'])
            span(entry['answer_span'],outputs[key])
            if entry['source_span'] is not None:span(entry['source_span'],reference_rows[key]['source_text'])
            coverage[entry['dimension']].append(entry)
        for dimension in DIMENSIONS:
            item=row[dimension]
            if item is None:continue
            fields(item,('judgment','rationale'))
            require(item['judgment'] in ('supported','unsupported','uncertain','not_observable'),'invalid_judgment');text(item['rationale'])
            if item['judgment'] in ('supported','unsupported'):
                require(bool(coverage[dimension]),'judgment_needs_answer_span')
            if dimension=='citation_entailment_and_coverage' and item['judgment']=='supported':
                require(any(e['source_span'] is not None for e in coverage[dimension]),'supported_citation_needs_source_span')
            if item['judgment'] in ('uncertain','not_observable'):unresolved+=1
        if row['rationale'] is not None:text(row['rationale'])
        answer_complete[key]=all(row[d] is not None for d in DIMENSIONS) and row['rationale'] is not None and row['frozen_reference_row_sha256'] is not None
    ready=ref_ready and answer['status']=='complete' and answer_metadata and bound_hash is not None and all(answer_complete.values())
    if answer['status']=='complete':require(ready,'incomplete_answers_marked_complete')
    return {'status':'structurally_complete_unverified' if ready else 'pending_labels',
        'reference_rows_structurally_filled':sum(ref_complete.values()),'answer_rows_structurally_filled':sum(answer_complete.values()),
        'uncertain_or_not_observable_judgments':unresolved,'packet_commit':PACKET_COMMIT,
        'authenticated_reviewer_qualification_verified':False,'independent_review_accepted':False,
        'quality_accepted':False,'grounding_score':None,'citation_correctness_score':None,'model_refusal_rate':None,
        'release_gate':'pending_external_owner_verification_and_review_acceptance',
        'scope':'Structure, frozen identity and quote matching only. Self-reported reviewer/owner references are not authenticated. Complete files may contain unsupported/uncertain judgments; no score, favorable verdict, reviewer agreement or release approval is inferred.'}


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--packet',type=Path,required=True)
    parser.add_argument('--references',type=Path,required=True)
    parser.add_argument('--answers',type=Path,required=True)
    args=parser.parse_args()
    try:
        packet=load_packet(args.packet);reference,raw=read(args.references);answer,_=read(args.answers)
        result=assess(reference,answer,raw,packet)
        print(json.dumps(result));return 0 if result['status']=='structurally_complete_unverified' else 2
    except (Invalid,OSError) as exc:
        print(json.dumps({'status':'invalid','code':str(exc) if isinstance(exc,Invalid) else 'input_unavailable',
            'quality_accepted':False,'release_gate':'pending','scope':'No input labels, identities, file paths or private text echoed.'}));return 1


if __name__=='__main__':raise SystemExit(main())
