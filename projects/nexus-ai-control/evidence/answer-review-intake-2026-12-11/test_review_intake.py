"""Canned offline intake tests only; no human labels, model or acceptance."""
import copy
import json
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest

sys.dont_write_bytecode=True
sys.path.insert(0,str(Path(__file__).resolve().parent))
import review_intake as tool

HERE=Path(__file__).resolve().parent
PACKET=HERE.parent/'answer-trace-b676f65-2026-12-11'


class IntakeTests(unittest.TestCase):
    def setUp(self):
        self.packet=tool.load_packet(PACKET)
        self.reference=copy.deepcopy(self.packet[0]);self.answer=copy.deepcopy(self.packet[1])

    def result(self,reference=None,answer=None,raw=None):
        reference=self.reference if reference is None else reference
        return tool.assess(reference,self.answer if answer is None else answer,
            tool.canonical(reference) if raw is None else raw,self.packet)

    def complete_fixture(self,judgment='supported'):
        # These labels exist only in test memory; they are never reviewer evidence.
        for document in [self.reference,self.answer]:
            document.update(status='complete',reviewer='CANNED-TEST-IDENTITY',
                qualifications_verified_by_owner='CANNED-NOT-VERIFIED',
                independence_attestation='CANNED INPUT ONLY; not a qualified review or attestation.')
        for row in self.reference['rows']:
            row.update(answerability='answerable',required_supported_facts=['CANNED schema fixture'],
                supporting_source_spans=[{'start':0,'end':len(row['source_text']),'text':row['source_text']}],
                acceptable_answer_or_abstention_variants=['CANNED variant'],language_requirements='CANNED',rationale='CANNED')
        self.answer['completed_reference_file_sha256']=tool.digest(tool.canonical(self.reference))
        refs={r['case']:r for r in self.reference['rows']}
        for row in self.answer['rows']:
            ref=refs[row['case']];answer=self.packet[2][row['case']]
            row['frozen_reference_row_sha256']=tool.digest(tool.canonical(ref));row['rationale']='CANNED'
            for dimension in tool.DIMENSIONS:
                row[dimension]={'judgment':judgment,'rationale':'CANNED schema input, not an actual judgment.'}
                row['answer_and_source_spans'].append({'dimension':dimension,
                    'answer_span':{'start':0,'end':len(answer),'text':answer},
                    'source_span':{'start':0,'end':len(ref['source_text']),'text':ref['source_text']},'rationale':'CANNED'})

    def test_blank_published_templates_stay_pending(self):
        result=self.result();self.assertEqual(result['status'],'pending_labels')
        self.assertFalse(result['quality_accepted']);self.assertEqual(result['reference_rows_structurally_filled'],0)

    def test_all_canned_supported_labels_still_cannot_accept_quality_or_reviewer(self):
        self.complete_fixture();result=self.result()
        self.assertEqual(result['status'],'structurally_complete_unverified')
        for key in ['quality_accepted','independent_review_accepted','authenticated_reviewer_qualification_verified']:
            self.assertIs(result[key],False)
        for key in ['grounding_score','citation_correctness_score','model_refusal_rate']:self.assertIsNone(result[key])
        self.assertEqual(result['release_gate'],'pending_external_owner_verification_and_review_acceptance')

    def test_completed_uncertain_judgments_remain_unresolved(self):
        self.complete_fixture('uncertain');result=self.result()
        self.assertEqual(result['uncertain_or_not_observable_judgments'],36)
        self.assertFalse(result['quality_accepted'])

    def test_arabic_span_uses_unicode_codepoints(self):
        value='صيانة عربية';tool.span({'start':0,'end':5,'text':value[:5]},value)
        with self.assertRaises(tool.Invalid):tool.span({'start':0,'end':5,'text':'wrong'},value)

    def test_reordered_rows_are_allowed(self):
        self.reference['rows'].reverse();self.answer['rows'].reverse()
        self.assertEqual(self.result()['status'],'pending_labels')

    def test_unknown_case_duplicate_missing_and_eight_case_formats_reject(self):
        for change in ['unknown','duplicate','missing','eight_format']:
            with self.subTest(change=change):
                ref=copy.deepcopy(self.reference)
                if change=='unknown':ref['rows'][0]['case']='other'
                if change=='duplicate':ref['rows'][0]=copy.deepcopy(ref['rows'][1])
                if change=='missing':ref['rows'].pop()
                if change=='eight_format':ref['format']='nexus-synthetic-answer-cases'
                with self.assertRaises(tool.Invalid):self.result(reference=ref)

    def test_reference_source_or_query_mutation_rejects(self):
        for field in ['query','source_text','query_sha256','source_text_sha256']:
            ref=copy.deepcopy(self.reference);ref['rows'][0][field]='changed'
            with self.subTest(field=field),self.assertRaises(tool.Invalid):self.result(reference=ref)

    def test_candidate_binding_changes_and_bool_version_reject(self):
        for field in self.answer['rows'][0]['binding']:
            answer=copy.deepcopy(self.answer);answer['rows'][0]['binding'][field]=True if field=='document_version' else 'changed'
            with self.subTest(field=field),self.assertRaises(tool.Invalid):self.result(answer=answer)

    def test_labels_before_frozen_references_reject(self):
        self.answer['rows'][0]['correctness']={'judgment':'supported','rationale':'CANNED'}
        with self.assertRaises(tool.Invalid):self.result()

    def test_nulls_marked_complete_reject(self):
        for which in ['reference','answer']:
            ref=copy.deepcopy(self.reference);answer=copy.deepcopy(self.answer)
            (ref if which=='reference' else answer)['status']='complete'
            with self.subTest(which=which),self.assertRaises(tool.Invalid):self.result(ref,answer)

    def test_changed_reference_bytes_reject_even_when_only_formatting_changes(self):
        self.complete_fixture()
        with self.assertRaises(tool.Invalid):self.result(raw=tool.canonical(self.reference)+b'\n')

    def test_changed_reference_row_with_rebound_file_hash_rejects(self):
        self.complete_fixture();self.reference['rows'][0]['rationale']='CANNED revised'
        self.answer['completed_reference_file_sha256']=tool.digest(tool.canonical(self.reference))
        with self.assertRaises(tool.Invalid):self.result()

    def test_supported_judgment_requires_matching_answer_span(self):
        self.complete_fixture();self.answer['rows'][0]['answer_and_source_spans']=[]
        with self.assertRaises(tool.Invalid):self.result()

    def test_supported_citation_requires_source_span(self):
        self.complete_fixture()
        for entry in self.answer['rows'][0]['answer_and_source_spans']:
            if entry['dimension']=='citation_entailment_and_coverage':entry['source_span']=None
        with self.assertRaises(tool.Invalid):self.result()

    def test_forged_answer_or_source_quote_and_boolean_offset_reject(self):
        for change in ['answer_quote','source_quote','boolean_offset']:
            self.setUp();self.complete_fixture();entry=self.answer['rows'][0]['answer_and_source_spans'][0]
            if change=='answer_quote':entry['answer_span']['text']='forged'
            if change=='source_quote':entry['source_span']['text']='forged'
            if change=='boolean_offset':entry['answer_span']['start']=False
            with self.subTest(change=change),self.assertRaises(tool.Invalid):self.result()

    def test_unknown_approval_field_and_boolean_owner_verification_reject(self):
        answer=copy.deepcopy(self.answer);answer['quality_accepted']=True
        with self.assertRaises(tool.Invalid):self.result(answer=answer)
        self.reference['qualifications_verified_by_owner']=True
        with self.assertRaises(tool.Invalid):self.result()

    def test_strict_json_input_bounds_and_encoding(self):
        bad=[b'{"x":1,"x":2}',b'{"x":1,"\\u0078":2}',b'{"x":NaN}',b'{"x":1e999}',
            b'['*65+b'0'+b']'*65,b'\xff',b' '*1048577]
        for raw in bad:
            with self.subTest(size=len(raw)),self.assertRaises(tool.Invalid):tool.parse(raw)
        self.assertEqual(tool.parse(json.dumps({'text':'['*100+'\\"'+']'*100}).encode())['text'],'['*100+'\\"'+']'*100)

    def test_cli_pending_is_nonzero_and_private_invalid_input_not_echoed(self):
        with tempfile.TemporaryDirectory(prefix='nexus-review-intake-test-') as directory:
            folder=Path(directory);ref=folder/'ref.json';answer=folder/'answer.json'
            ref.write_bytes(tool.canonical(self.reference));answer.write_bytes(tool.canonical(self.answer))
            args=[sys.executable,str(HERE/'review_intake.py'),'--packet',str(PACKET),'--references',str(ref),'--answers',str(answer)]
            result=subprocess.run(args,capture_output=True,text=True,check=False)
            self.assertEqual(result.returncode,2);self.assertEqual(json.loads(result.stdout)['status'],'pending_labels')
            self.reference['format']='PRIVATE-INPUT-SENTINEL';ref.write_bytes(tool.canonical(self.reference))
            result=subprocess.run(args,capture_output=True,text=True,check=False)
            self.assertEqual(result.returncode,1);self.assertNotIn('PRIVATE-INPUT-SENTINEL',result.stdout+result.stderr)

    def test_changed_pinned_packet_is_rejected(self):
        with tempfile.TemporaryDirectory(prefix='nexus-review-packet-test-') as directory:
            folder=Path(directory)
            pin=json.loads((HERE/'packet-pin.json').read_text())
            for rel in pin['files_sha256']:
                target=folder/rel;target.parent.mkdir(parents=True,exist_ok=True);shutil.copyfile(PACKET/rel,target)
            target=folder/'actual/report.json';target.write_bytes(target.read_bytes()+b'\n')
            with self.assertRaises(tool.Invalid):tool.load_packet(folder)

    def test_cli_complete_is_unverified_and_optimized_python_still_rejects_false_completion(self):
        with tempfile.TemporaryDirectory(prefix='nexus-review-cli-test-') as directory:
            folder=Path(directory);ref=folder/'ref.json';answer=folder/'answer.json'
            self.complete_fixture();ref.write_bytes(tool.canonical(self.reference));answer.write_bytes(tool.canonical(self.answer))
            args=[sys.executable,str(HERE/'review_intake.py'),'--packet',str(PACKET),'--references',str(ref),'--answers',str(answer)]
            result=subprocess.run(args,capture_output=True,text=True,check=False)
            self.assertEqual(result.returncode,0);data=json.loads(result.stdout)
            self.assertEqual(data['status'],'structurally_complete_unverified');self.assertFalse(data['quality_accepted'])
            self.reference=copy.deepcopy(self.packet[0]);self.answer=copy.deepcopy(self.packet[1]);self.answer['status']='complete'
            ref.write_bytes(tool.canonical(self.reference));answer.write_bytes(tool.canonical(self.answer))
            result=subprocess.run([args[0],'-O',*args[1:]],capture_output=True,text=True,check=False)
            self.assertEqual(result.returncode,1);self.assertFalse(json.loads(result.stdout)['quality_accepted'])


if __name__=='__main__':unittest.main(verbosity=2)
