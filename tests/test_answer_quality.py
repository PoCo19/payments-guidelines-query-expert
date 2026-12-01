"""Source-independent regressions for bounded repair and evidence presentation."""
import json
import unittest
from types import SimpleNamespace
from unittest.mock import Mock

from claim_repair import select_repair_sources, repair_claims
from evidence_spans import source_spans
from research import check_answer_coverage
from scope_guard import referenced_introduction_issue


class IntroductionTests(unittest.TestCase):
    def test_referenced_process_is_not_a_proven_introduction(self):
        text='Members may use automatic balance replenishment as per the Cedar procedure issued earlier.'
        self.assertIsNotNone(referenced_introduction_issue('This notice introduces a new automatic balance replenishment rule.',[dict(text=text)]))
        self.assertIsNone(referenced_introduction_issue('This notice refers to automatic balance replenishment.',[dict(text=text)]))
        self.assertIsNone(referenced_introduction_issue('This notice does not introduce automatic balance replenishment.',[dict(text=text)]))

    def test_explicit_introduction_still_goes_to_semantic_check(self):
        text='We introduce automatic balance replenishment for enrolled merchants. It uses automatic balance replenishment as per the Cedar policy.'
        self.assertIsNone(referenced_introduction_issue('The notice introduces automatic balance replenishment for enrolled merchants.',[dict(text=text)]))

    def test_reference_does_not_contaminate_different_amendment(self):
        text='The payment ceiling increases to 640 credits. Automatic balance replenishment is offered as per the Cedar procedure.'
        self.assertIsNone(referenced_introduction_issue('This notice introduces a new payment ceiling of 640 credits.',[dict(text=text)]))

    def test_unsupported_introduction_is_withheld_without_model_override(self):
        engine=SimpleNamespace(config={'generation_model':'test'},ollama=Mock())
        from claim_check import check_claims
        kept,flagged,_=check_claims(engine,[dict(text='The notice introduces automatic balance replenishment.',sources=['S1'])],
            [dict(citation='S1',text='Use automatic balance replenishment as per the Cedar instruction.')])
        self.assertFalse(kept);self.assertTrue(flagged);engine.ollama.assert_not_called()


class RepairSelectionTests(unittest.TestCase):
    def source(self, key, text, **extra):
        return dict(citation=key,document_id='doc-'+key,page=1,text=text,**extra)

    def test_relevant_late_passage_displaces_unrelated_first_six(self):
        sources=[self.source('S1','Document opening and contact address.')]
        sources += [self.source('S'+str(i),'Appendix: unrelated services and postal addresses.') for i in range(2,8)]
        sources += [self.source('S8','Inactive accounts with no transactions for nine months must have balances refunded by 8 May.')]
        claim=dict(text='Inactive account balances must be refunded after nine months.',sources=['S1'])
        selected=select_repair_sources(sources,claim,'What happens to inactive accounts?')
        self.assertIn('S8',[s['citation'] for s in selected])
        self.assertEqual(selected[0]['citation'],'S1')
        self.assertLessEqual(len(selected),6)

    def test_order_and_publisher_do_not_determine_selection(self):
        attached=self.source('S1','Opening')
        distractors=[self.source('S'+str(i),'Unrelated mailing address.',issuer='Largest regulator') for i in range(2,9)]
        target=self.source('S20','Replenishment requires account-holder consent.',issuer='Unknown cooperative')
        claim=dict(text='Replenishment requires consent.',sources=['S1'])
        for sources in ([attached]+distractors+[target],[target]+list(reversed(distractors))+[attached]):
            selected=select_repair_sources(sources,claim,'Who consents to replenishment?')
            self.assertIn('S20',[s['citation'] for s in selected])

    def test_unknown_and_quarantined_sources_cannot_enter_repair(self):
        sources=[self.source('S1','Ordinary rule.'),self.source('S2','Target rule.',generation_eligible=False)]
        claim=dict(text='Target rule.',sources=['S1','S999'])
        self.assertEqual([s['citation'] for s in select_repair_sources(sources,claim,'Target')],['S1'])

    def test_companion_requires_same_document_page(self):
        a=self.source('S1','Rule',citation_companions=['S2','S3'])
        b=self.source('S2','Exception',document_type='Manual');b['document_id']=a['document_id']
        c=self.source('S3','Other document exception')
        selected=select_repair_sources([a,c,b],dict(text='Rule',sources=['S1']),'Rule')
        self.assertEqual(selected[1]['citation'],'S2')

    def test_inline_label_is_selection_hint_not_automatic_acceptance(self):
        sources=[self.source('S'+str(i),'Other provision.') for i in range(1,9)]
        claim=dict(text='The revised rule (S8) requires consent.',sources=['S1'],draft_index=1,review_reasons=['Missing support'])
        selected=select_repair_sources(sources,claim,'What changed?')
        self.assertIn('S8',[s['citation'] for s in selected])
        engine=SimpleNamespace(config={'generation_model':'test'},ollama=Mock(side_effect=[
            dict(response=json.dumps(dict(status='repairable',text='Consent is required.',sources=['S8']))),
            dict(response=json.dumps(dict(status='unsupported',evidence_ids=['S8.1'])))]))
        kept,flagged,_,_=repair_claims(engine,[],[claim],[],sources,'What changed?')
        self.assertFalse(kept);self.assertTrue(flagged)


class EvidencePresentationTests(unittest.TestCase):
    def test_exact_source_text_round_trip(self):
        text=('A sentence with a qualification. '*110)+'\n| Label | Old | New |\n| Amber | 73 | 91 |\nException: pilot accounts only.'
        anchors,records=source_spans([dict(citation='S8',text=text,document_id='manual',page=3,section_heading='Ceilings')],limit=2400)
        self.assertEqual(''.join(a['quote'] for a in anchors.values()),text)
        self.assertEqual(records[0]['section_heading'],'Ceilings')
        self.assertEqual(records[0]['page'],3)

    def test_coverage_preserves_table_and_literal_identifiers(self):
        text=('Background. '*40)+'\n| Category | Single | Daily |\n| Amber | 73 | 219 |\nException: verified accounts only.'
        sources=[dict(citation='S8',text=text,document_id='manual'),dict(citation='S2',text='Earlier manual.',document_id='old')]
        engine=SimpleNamespace(config={'generation_model':'test'},ollama=Mock(return_value=dict(response=json.dumps(dict(findings=[dict(kind='scope_unclear',reason='Check eligibility',evidence_ids=['S8.1'])])))))
        result=check_answer_coverage(engine,[dict(text='Amber ceiling is 73.',sources=['S8'])],sources,dict(query='What is the ceiling?',entity='',requested_aspects=['rule','scope']))
        self.assertEqual(result['status'],'issues_flagged')
        self.assertEqual(result['findings'][0]['quotes'][0]['quote'],text)
        self.assertEqual(engine.ollama.call_count,1)


if __name__=='__main__':unittest.main()
