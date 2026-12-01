import copy
import json
from pathlib import Path
import tempfile
from types import SimpleNamespace
import unittest
from unittest.mock import patch, Mock
import urllib.error
from conversations import ConversationStore, clarification, resolve_question
from npci_monitor import Monitor, parse_listing, SafeRedirect, failure_message
from npci_scope import is_npci, official_url, validate_intake


class ConversationTests(unittest.TestCase):
    def setUp(self):
        self.tmp=tempfile.TemporaryDirectory();self.addCleanup(self.tmp.cleanup)
        self.store=ConversationStore(Path(self.tmp.name)/'threads.sqlite3')
        self.engine=SimpleNamespace(config={'generation_model':'fixture'},fingerprint='corpus-one',answer=Mock(return_value=clarification('Source-backed fixture')))
        self.item=self.store.create()
    def send(self,query,**kwargs):
        item=self.store.get(self.item['id'])
        return self.store.answer(self.engine,dict(query=query,conversation_id=item['id'],conversation_revision=item['revision'],series='',document_ids=[],**kwargs))
    def resolver(self,decision,question='',clarify=''):
        return patch('conversations.local_json',return_value={'message':{'content':json.dumps(dict(decision=decision,question=question,clarification=clarify))}})
    def test_first_turn_unchanged_and_persistent(self):
        with patch('conversations.local_json') as call:self.send('What is UPI Lite?');call.assert_not_called()
        self.assertEqual(self.engine.answer.call_args.args[0]['query'],'What is UPI Lite?')
        restored=ConversationStore(self.store.path).get(self.item['id'])
        self.assertEqual(restored['revision'],1);self.assertEqual(len(restored['turns']),1)
    def test_followup_uses_old_answer_only_for_resolution_and_retrieves_again(self):
        self.engine.answer.return_value=clarification('INVENTED OLD ANSWER 99999')
        self.send('What is UPI Lite?')
        with self.resolver('followup','What are UPI Lite limits?') as model:
            self.send('What are its limits?')
            self.assertIn('INVENTED OLD ANSWER',json.dumps(model.call_args.args))
        self.assertEqual(self.engine.answer.call_args.args[0]['query'],'What are UPI Lite limits?')
        self.assertNotIn('INVENTED OLD ANSWER',json.dumps(self.engine.answer.call_args.args))
        self.assertEqual(self.engine.answer.call_count,2)
    def test_resolver_cannot_invent_reference(self):
        self.send('What is UPI Lite?')
        with self.resolver('followup','What does OC9999 say?'):
            r=self.send('What did it say?')
        self.assertEqual(r['conversation']['resolution'],'resolution_unavailable');self.assertFalse(r['sources'])
        self.assertEqual(self.engine.answer.call_count,1)
    def test_topic_switch_preserves_latest_exact_question(self):
        self.send('What is UPI Lite?')
        with self.resolver('standalone','Injected alternative'):
            self.send('Explain NACH mandates')
        self.assertEqual(self.engine.answer.call_args.args[0]['query'],'Explain NACH mandates')
    def test_ambiguous_followup_asks_without_retrieval(self):
        self.send('Compare wallet balance and transaction limits')
        with self.resolver('clarify',clarify='Which of those two limits?'):
            r=self.send('When did it change?')
        self.assertEqual(r['answer'],'Which of those two limits?');self.assertEqual(self.engine.answer.call_count,1)
    def test_scope_change_does_not_import_old_scope(self):
        self.send('What is UPI Lite?')
        item=self.store.get(self.item['id'])
        with patch('conversations.local_json') as call:
            r=self.store.answer(self.engine,dict(query='What is the limit?',series='RuPay',document_ids=[],conversation_id=item['id'],conversation_revision=item['revision']))
            call.assert_not_called()
        self.assertEqual(r['conversation']['resolution'],'scope_changed')
        self.assertEqual(self.engine.answer.call_args.args[0]['query'],'What is the limit?')
    def test_stale_revision_and_deleted_thread_rejected(self):
        self.send('First question')
        with self.assertRaisesRegex(ValueError,'changed'):self.store.answer(self.engine,dict(query='Q',conversation_id=self.item['id'],conversation_revision=0))
        self.store.delete(self.item['id'])
        with self.assertRaisesRegex(ValueError,'not found'):self.store.get(self.item['id'])
    def test_failed_request_and_recovery_preserve_history(self):
        self.engine.answer.side_effect=OSError('model down')
        with self.assertRaises(OSError):self.send('First question')
        self.assertEqual(self.store.get(self.item['id'])['turns'][0]['status'],'failed')
        with self.store.db() as db:db.execute("UPDATE conversation_turns SET status='running'")
        self.store.recover();self.assertIn('Interrupted',self.store.get(self.item['id'])['turns'][0]['error'])
    def test_changed_corpus_notice_and_export(self):
        self.send('What is UPI Lite?');self.engine.fingerprint='corpus-two'
        with self.resolver('standalone'):r=self.send('What is RuPay?')
        self.assertTrue(any('library changed' in w for w in r['warnings']))
        export=self.store.export(self.item['id']);self.assertIn('corpus-one',export);self.assertIn('corpus-two',export)
    def test_clarification_choice(self):
        r=clarification('Choose a product');r['retrieval_trace']['clarification']={'question':'Which product?','options':['UPI','RuPay']}
        self.engine.answer.return_value=r;self.send('Explain Tap & Pay')
        with patch('conversations.local_json') as model:self.send('UPI');model.assert_not_called()
        self.assertEqual(self.engine.answer.call_args.args[0]['series'],'UPI')
        self.assertEqual(self.engine.answer.call_args.args[0]['query'],'Explain Tap & Pay')
    def test_literal_document_followup_uses_user_reference_without_model(self):
        self.send('What does UPI OC 169 say?')
        with patch('conversations.local_json') as model:
            r=self.send('What is the wallet balance limit in that circular?');model.assert_not_called()
        self.assertEqual(r['conversation']['resolved_query'],'What is the wallet balance limit in UPI OC 169?')
    def test_abbreviated_new_reference_preserves_product_without_inventing_relation(self):
        self.send('What does UPI OC 169 say?')
        with patch('conversations.local_json') as model:
            r=self.send('What changed in OC 169A?');model.assert_not_called()
        self.assertEqual(r['conversation']['resolved_query'],'UPI: What changed in OC 169A?')
        self.assertNotIn('169 ',r['conversation']['resolved_query'])
    def test_multiple_document_referents_require_clarification(self):
        self.send('Compare OC 71 and OC 127 in UPI')
        r=self.send('When was that circular issued?')
        self.assertEqual(r['conversation']['resolution'],'clarify');self.assertEqual(self.engine.answer.call_count,1)
    def test_topic_vocabulary_is_registry_driven(self):
        self.engine.registry=SimpleNamespace(rules=[dict(pattern=r'violet\s+wallet')])
        self.send('What is Violet Wallet?')
        with patch('conversations.local_json') as model:
            r=self.send('What are its limits?');model.assert_not_called()
        self.assertEqual(r['conversation']['resolved_query'],"What are Violet Wallet's limits?")


class MonitorTests(unittest.TestCase):
    def setUp(self):
        self.tmp=tempfile.TemporaryDirectory();self.addCleanup(self.tmp.cleanup)
        self.row={'id':13,'sections':['circulars'],'title':'Circular example','pdf_url':'https://www.npci.org.in/uploads/example.pdf'}
        self.raw=json.dumps({'items':[self.row],'item_count':1}).encode()
        self.monitor=Monitor(self.tmp.name,['upi'],Mock(return_value=self.raw))
    def test_baseline_duplicate_new_and_changed(self):
        self.monitor.check();self.monitor.check()
        self.assertEqual(self.monitor.status()['documents'][0]['event'],'baseline')
        changed=dict(self.row,title='Revised example')
        raw=json.dumps({'items':[changed,dict(self.row,id=14,title='New item',pdf_url=None)]}).encode()
        self.monitor.fetcher.return_value=raw;self.monitor.check()
        docs=self.monitor.status()['documents'];self.assertEqual({r['event'] for r in docs},{'changed_listing','new_listing'})
        self.assertEqual(next(r for r in docs if r['key']=='upi:14')['availability'],'unavailable')
        with self.monitor.db() as db:self.assertEqual(db.execute('SELECT count(*) FROM monitor_events').fetchone()[0],3)
    def test_403_retains_success_and_is_not_no_updates(self):
        self.monitor.check();before=self.monitor.status()['sources'][0]['last_success']
        self.monitor.fetcher.side_effect=urllib.error.HTTPError('url',403,'Forbidden',{},None)
        state=self.monitor.check();self.assertEqual(state['last_run']['status'],'failed')
        self.assertEqual(state['sources'][0]['last_success'],before);self.assertIn('no new-publication conclusion',state['sources'][0]['error'])
        self.assertEqual(state['documents'][0]['last_seen'],before)
        with self.monitor.db() as db:self.assertEqual(db.execute('SELECT count(*) FROM monitor_events').fetchone()[0],1)
        self.monitor.fetcher.side_effect=None
        state=self.monitor.check()
        self.assertEqual(state['last_run']['status'],'completed')
        self.assertIsNone(state['sources'][0]['error'])
        self.assertEqual(state['documents'][0]['event'],'baseline')
    def test_start_check_claims_lease_before_returning(self):
        with patch('npci_monitor.threading.Thread') as worker:
            self.assertTrue(self.monitor.start_check()['started'])
            self.assertEqual(self.monitor.status()['last_run']['status'],'running')
            with self.assertRaisesRegex(ValueError,'already running'):self.monitor.start_check()
            worker.assert_called_once()
            worker.return_value.start.assert_called_once()
    def test_worker_start_failure_releases_lease(self):
        with patch('npci_monitor.threading.Thread') as worker:
            worker.return_value.start.side_effect=RuntimeError('worker unavailable')
            with self.assertRaises(RuntimeError):self.monitor.start_check()
        self.assertEqual(self.monitor.status()['last_run']['status'],'interrupted')
        self.assertEqual(self.monitor.check()['last_run']['status'],'completed')
    def test_unexpected_abort_is_not_reported_as_success(self):
        with patch.object(self.monitor,'acquire',side_effect=KeyboardInterrupt):
            with self.assertRaises(KeyboardInterrupt):self.monitor.check()
        self.assertEqual(self.monitor.status()['last_run']['status'],'interrupted')
    def test_connection_and_rate_limit_errors_are_distinct(self):
        self.assertIn('HTTP 429',failure_message(urllib.error.HTTPError('url',429,'Limited',{},None)))
        self.assertIn('timed out',failure_message(TimeoutError()))
        self.assertIn('Connection',failure_message(urllib.error.URLError('offline')))
        self.assertIn('HTTP 503',failure_message(urllib.error.HTTPError('url',503,'Unavailable',{},None)))
        self.assertIn('ValueError',failure_message(ValueError('Incomplete page')))
    def test_parser_rejects_empty_partial_html_and_external_links(self):
        for value in ({'data':[]},{'items':[self.row],'item_count':2},{'data':[self.row],'meta':{'pagination':{'pageCount':2}}},{'items':[dict(self.row,pdf_url='https://evil.example/a.pdf')]}):
            with self.assertRaises(ValueError):parse_listing(json.dumps(value).encode(),'upi')
        with self.assertRaises(ValueError):parse_listing(b'<html>Access denied</html>','upi')
    def test_unavailable_download_cannot_infer_content(self):
        self.monitor.record('upi',json.dumps({'items':[dict(self.row,pdf_url=None)]}).encode())
        with self.assertRaisesRegex(ValueError,'unavailable'):self.monitor.download('upi:13')
    def test_download_requires_actual_pdf(self):
        self.monitor.check();self.monitor.fetcher.return_value=b'<html>Forbidden</html>'
        with self.assertRaisesRegex(ValueError,'PDF'):self.monitor.download('upi:13')
    def test_schedule_and_persistence(self):
        self.monitor.settings(dict(enabled=False,interval_hours=24))
        state=Monitor(self.tmp.name,['upi']).status();self.assertFalse(state['settings']['enabled']);self.assertIsNone(state['next_check_epoch'])
        with self.assertRaises(ValueError):self.monitor.settings(dict(enabled=True,interval_hours=0))
    def test_concurrent_lease_rejects_second_run(self):
        import time
        with self.monitor.db() as db:db.execute('INSERT INTO monitor_runs VALUES(?,?,?,NULL)',('fixture',time.time(),'running'))
        with self.assertRaisesRegex(ValueError,'already running'):self.monitor.check()
        self.monitor.fetcher.assert_not_called()
    def test_expired_interrupted_check_recovers_before_next_interval(self):
        import time
        with self.monitor.db() as db:db.execute('INSERT INTO monitor_runs VALUES(?,?,?,NULL)',('fixture',time.time()-1801,'running'))
        self.assertTrue(self.monitor.due(self.monitor.status()))
        self.monitor.check()
        self.assertEqual(self.monitor.status()['last_run']['status'],'completed')
        with self.monitor.db() as db:self.assertEqual(db.execute("SELECT status FROM monitor_runs WHERE id='fixture'").fetchone()[0],'interrupted')
        self.assertFalse(self.monitor.due(self.monitor.status()))
    def test_unchanged_listing_updates_last_seen_without_new_event(self):
        with patch('npci_monitor.stamp',return_value='2026-11-27T00:00:00Z'):self.monitor.record('upi',self.raw)
        with patch('npci_monitor.stamp',return_value='2026-11-28T00:00:00Z'):self.monitor.record('upi',self.raw)
        row=self.monitor.status()['documents'][0]
        self.assertEqual(row['first_seen'],'2026-11-27T00:00:00Z')
        self.assertEqual(row['last_seen'],'2026-11-28T00:00:00Z')
        with self.monitor.db() as db:self.assertEqual(db.execute('SELECT count(*) FROM monitor_events').fetchone()[0],1)
    def test_actual_npci_pagination_and_access_flags(self):
        first={'status':200,'data':{'pageNum':1,'size':1,'totalCount':2,'files':[{'id':1,'fileName':'One','media':{'url':'/uploads/one.pdf'},'yearLabel':'FY 26-27'}]}}
        second={'status':200,'data':{'pageNum':2,'size':1,'totalCount':2,'files':[{'id':2,'fileName':'Two','media':{'url':'/uploads/private.pdf'},'isDownloadable':False,'isViewable':False}]}}
        self.monitor.fetcher.side_effect=[json.dumps(first).encode(),json.dumps(second).encode()]
        state=self.monitor.check();self.assertEqual(state['last_run']['status'],'completed')
        self.assertEqual(len(state['documents']),2)
        self.assertEqual(next(r for r in state['documents'] if r['key']=='upi:2')['file_url'],'')
        self.assertIn('pageNum=2',self.monitor.fetcher.call_args.args[0])
    def test_inconsistent_pagination_does_not_commit_partial_rows(self):
        first={'data':{'pageNum':1,'size':1,'totalCount':2,'files':[{'id':1,'fileName':'One','media':None}]}}
        self.monitor.fetcher.side_effect=[json.dumps(first).encode(),json.dumps(first).encode()]
        state=self.monitor.check();self.assertEqual(state['last_run']['status'],'failed');self.assertFalse(state['documents'])


class ScopeTests(unittest.TestCase):
    def test_npci_rollback_blocks_mixed_release_without_changing_active_config(self):
        from tools import document_pipeline as pipeline
        with tempfile.TemporaryDirectory() as temp,patch.object(pipeline,'ROOT',Path(temp)),patch.object(pipeline,'input_hashes',return_value={}):
            root=Path(temp);directory=root/'data/releases/fixture';directory.mkdir(parents=True)
            active=root/'config.json';pipeline.write(active,dict(source_scope='npci'))
            previous=directory/'previous_config.json';pipeline.write(previous,dict(data_dir='historical-mixed'))
            state=dict(status='active',active_config=str(active),activated_config_sha256=pipeline.sha(active.read_bytes()),baseline=str(root/'baseline'),baseline_inputs={},previous_config_copy_sha256=pipeline.sha(previous.read_bytes()))
            pipeline.write(directory/'intake_state.json',state);before=active.read_bytes()
            with self.assertRaisesRegex(ValueError,'mixed-source'):pipeline.rollback('fixture')
            self.assertEqual(active.read_bytes(),before)
            self.assertEqual(pipeline.read(directory/'intake_state.json')['status'],'active')
            pipeline.write(previous,dict(source_scope='npci',data_dir='prior-npci'))
            state['previous_config_copy_sha256']=pipeline.sha(previous.read_bytes());pipeline.write(directory/'intake_state.json',state)
            pipeline.rollback('fixture');self.assertEqual(pipeline.read(active)['data_dir'],'prior-npci')
    def test_busy_port_does_not_recover_another_server_conversation(self):
        import app
        with patch('sys.argv',['app.py','serve']),patch('app.Engine'),patch('app.read_json',return_value={}),patch('app.ThreadingHTTPServer',side_effect=OSError('address in use')),patch('conversations.ConversationStore') as store,patch('npci_monitor.Monitor') as monitor:
            with self.assertRaises(OSError):app.main()
            store.assert_not_called();monitor.assert_not_called()
    def test_provenance_not_missing_issuer_default(self):
        self.assertTrue(is_npci({'source_listing':'https://www.npci.org.in/circulars/upi'}))
        self.assertFalse(is_npci({'subject':'NPCI requirements'}))
        self.assertFalse(is_npci({'issuer':'RBI','source_listing':'https://www.npci.org.in/circulars/upi'}))
    def test_intake_boundary(self):
        for item in ({'issuer':'RBI','source_url':'https://www.rbi.org.in/a.pdf'},{'issuer':'NPCI','source_url':'https://evil.example/a.pdf'}):
            with self.assertRaises(ValueError):validate_intake({'source_scope':'npci'},item)
        validate_intake({'source_scope':'npci'},{'issuer':'NPCI','source_url':'https://www.npci.org.in/uploads/a.pdf'})
    def test_url_boundary(self):
        for url in ('http://www.npci.org.in/a','https://www.npci.org.in.evil/a','https://user@www.npci.org.in/a','https://www.npci.org.in:999/a'):
            self.assertFalse(official_url(url))


if __name__=='__main__':unittest.main()
