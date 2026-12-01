import copy
import json
from pathlib import Path
import tempfile
import unittest
from unittest.mock import Mock,patch
from urllib.parse import parse_qs,urlsplit
from npci_browser import collect_sections,sections_from_metadata
from npci_monitor import Monitor,parse_listing
from source_lifecycle import SourceLifecycle,reject_withdrawn,pending_identity_review
from monitor_analysis import validate_findings


def metadata(extra=()):
    return dict(status=200,data=[dict(tabDetails=[dict(tabName='Circulars',tabKey=None)]+list(extra))])


def reply(rows,page=1,total=None,size=100):
    return dict(status=200,data=dict(pageNum=page,size=size,totalCount=len(rows) if total is None else total,files=rows))


class SectionTests(unittest.TestCase):
    def setUp(self):self.row=dict(id=1,fileName='Network OC 007 FY 26-27 Example provision',media={'url':'/uploads/example.pdf'})
    def test_absent_optional_tabs_are_not_requested(self):
        get=Mock(side_effect=[metadata(),reply([self.row])]);value=collect_sections('upi',get)
        self.assertEqual(get.call_count,2);self.assertEqual(value['items'][0]['sections'],['circulars'])
    def test_singular_consolidated_and_shared_cancelled_identity(self):
        extra=[dict(tabName='Consolidated Circular',tabKey='a-compiled'),dict(tabName='Withdrawn Circulars',tabKey='a-withdrawn')]
        get=Mock(side_effect=[metadata(extra),reply([self.row]),reply([]),reply([self.row])])
        value=collect_sections('upi',get)
        self.assertEqual(value['item_count'],1)
        rows=parse_listing(json.dumps(value),'upi');self.assertEqual(rows[0]['section'],'cancelled')
        params=parse_qs(urlsplit(get.call_args.args[0]).query)
        self.assertEqual(params['tab'],['a-withdrawn']);self.assertEqual(params['isDefaultTab'],['false'])
    def test_all_pages_and_stable_counts(self):
        get=Mock(side_effect=[metadata(),reply([self.row],1,2,1),reply([dict(self.row,id=2)],2,2,1)])
        self.assertEqual(collect_sections('upi',get)['item_count'],2)
    def test_partial_page_repeated_identity_and_error_envelope_rejected(self):
        for second in [reply([],2,2,1),reply([self.row],2,2,1),dict(status=404,data={})]:
            with self.subTest(second=second),self.assertRaises(ValueError):
                collect_sections('upi',Mock(side_effect=[metadata(),reply([self.row],1,2,1),second]))
    def test_unknown_circular_section_does_not_silently_disappear(self):
        with self.assertRaisesRegex(ValueError,'Unrecognised'):
            sections_from_metadata(metadata([dict(tabName='Replaced Circulars',tabKey='replaced')]))
    def test_non_circular_tab_is_explicitly_outside_coverage(self):
        sections,ignored=sections_from_metadata(metadata([dict(tabName='Vendor List',tabKey='vendors')]))
        self.assertEqual(ignored,['Vendor List']);self.assertEqual(len(sections),1)
    def test_invalid_key_and_missing_section_key_rejected(self):
        for key in [None,'../outside','https://elsewhere']:
            with self.subTest(key=key),self.assertRaises(ValueError):
                sections_from_metadata(metadata([dict(tabName='Withdrawn Circulars',tabKey=key)]))


class LifecycleTests(unittest.TestCase):
    def setUp(self):
        self.temp=tempfile.TemporaryDirectory();self.addCleanup(self.temp.cleanup)
        self.monitor=Monitor(self.temp.name,['upi'],fetcher=Mock())
        self.row=dict(id=7,title='UPI OC 185 FY 23-24 Specific transaction conditions (Withdrawn)',sections=['circulars','cancelled'],pdf_url='https://www.npci.org.in/uploads/withdrawn.pdf')
        self.raw=json.dumps({'items':[self.row]}).encode();self.monitor.record('upi',self.raw)
        self.document=dict(id='old-source',series='UPI',availability='converted',listing_title='UPI OC 185 FY 23 24 Specific transaction conditions',source_pdf='https://www.npci.org.in/uploads/old.pdf')
    def lifecycle(self):
        obj=SourceLifecycle(self.monitor.path.resolve());obj.refresh();return obj
    def test_exact_title_links_old_pdf_url(self):
        self.assertEqual(self.lifecycle().match(self.document)['match'],'exact_listing_title_and_product')
    def test_number_suffix_product_and_topic_cannot_propagate_withdrawal(self):
        obj=self.lifecycle()
        self.assertIsNone(obj.match(dict(self.document,listing_title=self.document['listing_title'].replace('185','185B'))))
        self.assertIsNone(obj.match(dict(self.document,series='RuPay')))
        self.assertIsNone(obj.match(dict(self.document,listing_title='UPI OC 185 FY 23-24 A different subject')))
    def test_source_url_match_and_intake_rejection(self):
        with self.assertRaisesRegex(ValueError,'withdrawn'):
            reject_withdrawn(dict(source_url=self.row['pdf_url']),self.monitor.path.resolve())
    def test_formatting_only_identity_requires_exact_subject_reference_and_year(self):
        obj=self.lifecycle()
        doc=dict(self.document,listing_title='UPI OC185 Specific transaction conditions',fiscal_year='2023-24')
        self.assertEqual(obj.match(doc)['match'],'exact_product_reference_year_subject')
        for changes in [dict(fiscal_year='2022-23'),dict(fiscal_year=None),
                        dict(listing_title='UPI OC185B Specific transaction conditions'),
                        dict(listing_title='UPI OC185 Different transaction conditions')]:
            self.assertIsNone(obj.match(dict(doc,**changes)))
    def test_conflicting_year_in_withdrawn_listing_is_not_reconstructed(self):
        self.monitor.record('upi',json.dumps({'items':[dict(self.row,year='FY 22-23')]}).encode())
        self.assertIsNone(self.lifecycle().match(dict(self.document,listing_title='UPI OC185 Specific transaction conditions',fiscal_year='2023-24')))
    def test_cancelled_download_rejected_before_network(self):
        with self.assertRaisesRegex(ValueError,'withdrawn'):self.monitor.download('upi:7')
        self.monitor.fetcher.assert_not_called()
    def test_unclassified_download_rejected_before_network(self):
        self.monitor.record('upi',json.dumps({'items':[dict(self.row,id=8,sections=[])]}).encode())
        with self.assertRaisesRegex(ValueError,'unverified'):self.monitor.download('upi:8')
        self.monitor.fetcher.assert_not_called()
    def test_withdrawal_not_cleared_by_listing_reappearance_or_failed_scan(self):
        self.monitor.record('upi',json.dumps({'items':[dict(self.row,sections=['circulars'])]}).encode())
        self.assertEqual(self.monitor.status()['documents'][0]['section'],'cancelled')
        self.assertTrue(self.monitor.status()['documents'][0]['reinstatement_review_required'])
        self.monitor.fetcher.side_effect=TimeoutError();self.monitor.check()
        self.assertIsNotNone(self.lifecycle().match(self.document))
    def test_engine_eligibility_library_gate_and_saved_source_fingerprint(self):
        from app import Engine
        from work_items import snapshot
        engine=Engine.__new__(Engine);engine.config=dict(source_scope='npci',monitor_db=str(self.monitor.path.resolve()))
        engine.docs=[self.document];engine.by_id={self.document['id']:self.document};engine.pages=[];engine.fingerprint='same-corpus'
        engine.withdrawn_sources={};engine.refresh_lifecycle()
        self.assertFalse(engine.eligible(self.document))
        with patch('work_items.runtime_models',return_value={}):
            result=dict(sources=[dict(document_id='old-source')]);a=snapshot(engine,result)
            engine.withdrawn_sources={};engine.config={};b=snapshot(engine,result)
        self.assertNotEqual(a['sources'],b['sources']);self.assertEqual(a['corpus'],b['corpus'])
    def test_baseline_classification_does_not_queue_ai(self):
        self.monitor.record('upi',json.dumps({'items':[dict(self.row,id=8,sections=[])]}).encode())
        self.monitor.record('upi',json.dumps({'items':[dict(self.row,id=8,sections=['circulars'])]}).encode())
        item=next(x for x in self.monitor.status()['documents'] if x['key']=='upi:8')
        self.assertEqual(item['event'],'section_classified');self.assertIsNone(item['analysis'])
    def test_new_document_queues_analysis_and_invalidates_on_change(self):
        self.monitor.record('upi',json.dumps({'items':[dict(self.row,id=9,sections=['circulars'])]}).encode())
        item=next(x for x in self.monitor.status()['documents'] if x['key']=='upi:9')
        self.assertEqual(item['analysis']['status'],'pending')
    def test_unavailable_ai_is_not_success(self):
        self.monitor.record('upi',json.dumps({'items':[dict(self.row,id=9,sections=['circulars'])]}).encode())
        self.monitor.fetcher.side_effect=TimeoutError()
        result=self.monitor.analyse('upi:9');self.assertEqual(result['status'],'unavailable')
        self.assertIn('timed out',result['error'])
    def test_legacy_review_only_shows_matching_unresolved_document(self):
        root=Path(self.temp.name)
        candidate=dict(document_id='old-source',old_title=self.document['listing_title'],withdrawn_key='upi:7')
        (root/'identity_review.json').write_text(json.dumps([candidate]),encoding='utf-8')
        with patch('source_lifecycle.DEFAULT_SEED',root/'seed.json'):
            self.assertEqual(pending_identity_review([self.document],{}),[candidate])
            self.assertEqual(pending_identity_review([self.document],{'old-source':{}}),[])
            self.assertEqual(pending_identity_review([dict(self.document,listing_title='Changed source')],{}),[])
    def test_changed_listing_invalidates_prior_briefing(self):
        row=dict(self.row,id=9,sections=['circulars'])
        self.monitor.record('upi',json.dumps({'items':[row]}).encode())
        with self.monitor.db() as db:
            fp=db.execute('SELECT fingerprint FROM monitor_documents WHERE key=?',('upi:9',)).fetchone()[0]
            db.execute('INSERT OR REPLACE INTO monitor_analysis VALUES(?,?)',('upi:9',json.dumps(dict(status='completed',listing_fingerprint=fp))))
            body=json.loads(db.execute('SELECT body FROM monitor_documents WHERE key=?',('upi:9',)).fetchone()[0])
            body['section']='cancelled'
            db.execute('UPDATE monitor_documents SET body=? WHERE key=?',(json.dumps(body),'upi:9'))
        item=next(x for x in self.monitor.status()['documents'] if x['key']=='upi:9')
        self.assertEqual(item['analysis']['status'],'stale')


class AnalysisTests(unittest.TestCase):
    def test_source_quotes_and_page_ownership(self):
        pages={1:'Only registered participants may use this feature.',2:'An independent statement about another feature.'}
        claim=dict(statement='Participation is restricted.',page=1,quote=pages[1])
        valid,bad=validate_findings({'findings':[claim,dict(claim,page=2),dict(claim,quote='Invented unsupported quotation here.')]},pages)
        self.assertEqual(valid,[claim]);self.assertEqual(bad,2)
    def test_malformed_ai_output_rejected(self):
        for value in [None,{},dict(findings='text')]:
            with self.assertRaises(ValueError):validate_findings(value,{})


if __name__=='__main__':unittest.main()
