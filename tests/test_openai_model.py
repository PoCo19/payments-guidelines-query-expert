import unittest
from unittest.mock import patch

import openai_model
from app import Engine
from request_runtime import CURRENT, tracked_answer


class ProviderTests(unittest.TestCase):
    def test_cloud_routes_generation_only_and_keeps_credentials_out_of_result(self):
        class Fixture(Engine):
            def __init__(self):
                self.config = {'generation_model': 'local-fixture'}

            @tracked_answer
            def answer(self, request):
                self.ollama('/api/embed', {})
                response = self.ollama('/api/generate', {
                    'system': 'Return JSON', 'prompt': 'Fixture excerpt',
                    'format': {'type': 'object'}, 'options': {'num_predict': 100},
                })
                return {'answer': response['response']}

        engine = Fixture()
        with patch('openai_model.settings', return_value=('fixture-secret', 'cloud-fixture')), \
             patch('app.local_json', return_value={'response':'{}'}) as local, \
             patch('openai_model.openai_json', return_value={
                 'model':'cloud-snapshot', 'usage':{'prompt_tokens':10},
                 'choices':[{'finish_reason':'stop','message':{'content':'{}'}}],
             }) as remote:
            cloud = engine.answer({'mode':'generate','model_provider':'openai'})
            self.assertEqual(cloud['generation_model'],'cloud-snapshot')
            self.assertEqual(cloud['timing']['model_calls'][1]['prompt_tokens'],10)
            self.assertEqual(local.call_count,1)
            sent, key, _ = remote.call_args.args
            self.assertEqual(key,'fixture-secret')
            self.assertFalse(sent['store'])
            self.assertNotIn('fixture-secret',str(sent))
            self.assertNotIn('fixture-secret',str(cloud))
            engine.answer({'mode':'generate'})
            self.assertEqual(remote.call_count,1)
            self.assertEqual(local.call_count,3)
        self.assertIsNone(CURRENT.get())

    def test_missing_ollama_falls_back_to_keyword_without_leaving_cloud_mode(self):
        engine = Engine.__new__(Engine)
        engine.config = {}
        engine.store = None
        engine.vectors = []
        engine.withdrawn_sources = {}
        engine.refresh_lifecycle = lambda: None

        def retrieve(engine, query, method, *args):
            if method == 'hybrid':
                engine.ollama('/api/embed', {})
            return [], {'notes': []}

        with patch('openai_model.settings', return_value=('fixture-secret','cloud-fixture')), patch(
                'app.assemble', side_effect=retrieve) as assemble, patch(
                'app.local_json', side_effect=ConnectionRefusedError):
            response = engine.answer(dict(query='A question', method='hybrid', mode='generate', model_provider='openai'))
        self.assertEqual([c.args[2] for c in assemble.call_args_list],['hybrid','bm25'])
        self.assertEqual(response['model_provider'],'openai')
        self.assertEqual(response['retrieval_mode'],'bm25')
        self.assertEqual(response['response_status'],'abstained')
        self.assertTrue(any('Local embeddings were unavailable' in warning for warning in response['warnings']))

    def test_transport_failure_does_not_echo_sensitive_details(self):
        payload = {'system':'Fixture','prompt':'Fixture','format':{},'options':{'num_predict':100}}
        with patch('openai_model.settings', return_value=('fixture-secret','cloud-fixture')), \
             patch('openai_model.openai_json', side_effect=ValueError('fixture-secret')):
            with self.assertRaisesRegex(OSError, '^OpenAI API request failed$'):
                openai_model.complete(payload,1)
