"""Real localhost HTTP routing with synthetic evidence, no model or corpus writes."""
import json
import threading
import time
import unittest
import urllib.error
import urllib.request
from http.server import ThreadingHTTPServer
from app import Handler
from local_jobs import LocalJobs
from conversations import ConversationStore
from unittest.mock import patch
from tests import test_work_items as fixture


class WorkAPITests(unittest.TestCase):
    def setUp(self):
        fixture.WorkTests.setUp(self)
        class QuietHandler(Handler):
            def log_message(self,*args):pass
        QuietHandler.engine=self.engine
        QuietHandler.work=self.store
        QuietHandler.conversations=ConversationStore(self.path.parent / "conversations.sqlite3")
        QuietHandler.jobs=LocalJobs(lambda:self.engine,lambda e:None,self.path.parent/'config.json')
        self.server=ThreadingHTTPServer(('127.0.0.1',0),QuietHandler)
        self.addCleanup(self.server.server_close)
        self.addCleanup(self.server.shutdown)
        threading.Thread(target=self.server.serve_forever,daemon=True).start()
        self.base='http://127.0.0.1:'+str(self.server.server_port)

    def request(self,path,payload=None,headers=None):
        raw=None if payload is None else json.dumps(payload).encode()
        req=urllib.request.Request(self.base+path,data=raw,headers=headers or {'Content-Type':'application/json'})
        try:
            with urllib.request.urlopen(req,timeout=5) as r:return r.status,r.read(),r.headers
        except urllib.error.HTTPError as exc:return exc.code,exc.read(),exc.headers

    def test_create_generate_submit_export_http_journey(self):
        code,raw,_=self.request('/api/work-create',dict(query='Who qualifies?'))
        self.assertEqual(code,200);item=json.loads(raw)
        code,raw,_=self.request('/api/work-generate',dict(id=item['id'],revision=item['revision']))
        self.assertEqual(code,202);job=json.loads(raw)
        for _ in range(100):
            _,raw,_=self.request('/api/jobs?id='+job['id']);job=json.loads(raw)
            if job['status'] in ('completed','failed'):break
            time.sleep(.01)
        self.assertEqual(job['status'],'completed')
        item=job['result']
        code,raw,_=self.request('/api/work-review',dict(id=item['id'],revision=item['revision'],decision='submit'))
        self.assertEqual(code,200);self.assertEqual(json.loads(raw)['state'],'Needs review')
        code,raw,headers=self.request('/api/work-export?id='+item['id'])
        self.assertEqual(code,200);self.assertIn('text/markdown',headers['Content-Type'])
        self.assertIn(b'Needs review',raw);self.assertIn(b'[S1]',raw)

    def poll_runtime_job(self, job_id):
        deadline = time.monotonic() + 20
        while time.monotonic() < deadline:
            code, raw, _ = self.request('/api/jobs?id=' + job_id)
            self.assertEqual(code, 200)
            job = json.loads(raw)
            if job['status'] != 'running':
                return job
            time.sleep(.02)
        self.fail('Job did not finish')

    def test_runtime_records_question_retries_with_timestamps_and_outcomes(self):
        code, raw, _ = self.request('/api/conversation/create', {})
        self.assertEqual(code, 200)
        thread = json.loads(raw)
        entered, release = threading.Event(), threading.Event()
        self.addCleanup(release.set)
        request = dict(conversation_id=thread['id'], query='Same question', mode='generate')

        def first_attempt(payload):
            entered.set()
            if not release.wait(5):
                raise TimeoutError('Test worker did not resume')
            return dict(self.result, response_status='incomplete', model_provider='openai')

        def submit(revision):
            code, raw, _ = self.request('/api/conversation/answer', dict(request, conversation_revision=revision))
            self.assertEqual(code, 202)
            return json.loads(raw)['id']

        def dashboard():
            code, raw, _ = self.request('/api/question-runtime')
            self.assertEqual(code, 200)
            return json.loads(raw)

        with patch('conversations.resolve_question', return_value=('Same question','','standalone')):
            self.engine.answer.side_effect = first_attempt
            job = submit(thread['revision'])
            self.assertTrue(entered.wait(3))
            running = dashboard()
            self.assertEqual(running['totals']['running'],1)
            self.assertEqual(running['recent'][0]['status'],'running')
            code, raw, _ = self.request('/api/conversation/answer',request)
            self.assertEqual(code,400)
            self.assertIn('Another answer or import is running',json.loads(raw)['error'])
            release.set()
            self.assertEqual(self.poll_runtime_job(job)['status'],'completed')

            for outcome in ('model_unavailable', 'abstained'):
                _, raw, _ = self.request('/api/conversation?id=' + thread['id'])
                revision = json.loads(raw)['revision']
                self.engine.answer.side_effect = lambda payload: dict(self.result,response_status=outcome)
                self.assertEqual(self.poll_runtime_job(submit(revision))['status'],'completed')
            _, raw, _ = self.request('/api/conversation?id=' + thread['id'])
            revision = json.loads(raw)['revision']
            self.engine.answer.side_effect = ValueError('Controlled error')
            self.assertEqual(self.poll_runtime_job(submit(revision))['status'],'failed')
            self.assertEqual(self.poll_runtime_job(submit(revision))['status'],'failed')

        stats = dashboard()
        self.assertEqual(stats['totals'], dict(started=4,running=0,failed=2,completed=2))
        self.assertEqual([row['attempt'] for row in stats['recent']],[4,3,2,1])
        self.assertEqual([row['outcome'] for row in stats['recent']],
                         [None,'abstained','model_unavailable','incomplete'])
        self.assertEqual(stats['recent'][0]['status'],'failed')
        self.assertEqual(len({row['id'] for row in stats['recent']}),4)
        self.assertTrue(all(row['started'] and row['seconds'] is not None for row in stats['recent']))
        self.assertEqual(stats, ConversationStore(self.path.parent / 'conversations.sqlite3').runtime_stats())

    def test_runtime_counts_change_brief_hold_and_ready_separately(self):
        code, raw, _ = self.request('/api/work-create',
                                    dict(kind='impact',query='What changed?',document_ids=['a','b']))
        self.assertEqual(code,200)
        item = json.loads(raw)
        for expected in ('held','completed'):
            code, raw, _ = self.request('/api/work-generate',dict(id=item['id'],revision=item['revision']))
            self.assertEqual(code,202)
            result = self.poll_runtime_job(json.loads(raw)['id'])
            self.assertEqual(result['status'],'completed')
            item = result['result']
            _, raw, _ = self.request('/api/change-brief-runtime')
            snapshot = json.loads(raw)
            self.assertEqual(snapshot['recent'][0]['status'],expected)
            self.assertTrue(snapshot['recent'][0]['started'])
            self.assertIsNotNone(snapshot['recent'][0]['latency_ms'])
            if expected == 'held':
                self.result['sources'].append(dict(self.result['sources'][0],citation='S2',document_id='b'))
                self.result['claims'][0]['sources'].append('S2')

        self.assertEqual(snapshot['totals']['started'],2)
        self.assertEqual(snapshot['totals']['completed'],1)
        self.assertEqual(snapshot['totals']['held'],1)
        self.assertEqual(snapshot['latency']['samples'],2)
        _, raw, _ = self.request('/api/question-runtime')
        self.assertEqual(json.loads(raw)['totals']['started'],0)

    def test_reject_cross_origin_non_json_and_invalid_ids(self):
        for headers,expected in [
            ({'Content-Type':'application/json','Origin':'https://unrelated.example'},403),
            ({'Content-Type':'text/plain'},415),
            ({'Content-Type':'application/json','Host':'unrelated.example'},403)]:
            with self.subTest(headers=headers):
                self.assertEqual(self.request('/api/work-create',dict(query='Who qualifies?'),headers)[0],expected)
        self.assertEqual(self.request('/.env')[0],404)
        self.assertEqual(self.request('/%2eenv')[0],404)
        self.assertEqual(self.request('/api/work-item?id=missing')[0],400)
        self.assertEqual(self.request('/api/work-create',['not','object'])[0],400)

    def test_research_handoff_ignores_browser_supplied_evidence(self):
        _,raw,_=self.request('/api/answers',dict(query='Who qualifies?',mode='generate',scope='strict'))
        job=json.loads(raw)
        for _ in range(100):
            _,raw,_=self.request('/api/jobs?id='+job['id']);job=json.loads(raw)
            if job['status'] in ('completed','failed'):break
            time.sleep(.01)
        self.assertEqual(job['status'],'completed')
        code,raw,_=self.request('/api/work-import',dict(job_id=job['id'],text='Forged answer',result={'sources':[]}))
        self.assertEqual(code,200);item=json.loads(raw)
        self.assertIn('Only verified merchants',item['draft']['text'])
        self.assertNotIn('Forged',item['draft']['text'])
        self.assertEqual(item['draft']['origin_request']['scope'],'strict')
        code,raw,_=self.request('/api/work-visibility',dict(id=item['id'],revision=item['revision'],disposition='trash'))
        self.assertEqual(code,200);self.assertEqual(json.loads(raw)['disposition'],'trash')
        self.assertEqual(self.request('/api/work-import',dict(job_id='missing'))[0],400)

    def test_product_routes_and_related_identifier(self):
        for path in ('/work','/work?kind=query','/work?kind=impact','/work.css','/work.js','/runtime','/runtime.js'):
            self.assertEqual(self.request(path)[0],200,path)
        code,raw,_=self.request('/api/change-brief-runtime')
        self.assertEqual(code,200)
        self.assertEqual(json.loads(raw)['totals']['started'],0)
        self.engine.by_id['long-id']=dict(id='long-id',availability='converted')
        self.assertEqual(self.request('/api/work-related?id=long-id')[0],200)
        self.assertEqual(self.request('/api/work-related?id=missing')[0],400)


if __name__=='__main__':unittest.main()
