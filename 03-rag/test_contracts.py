"""Small checks for the HTTP contract, prompt boundary and fixture integrity."""
import json
import os
import unittest
from unittest.mock import patch
import httpx
import rag


class Contracts(unittest.TestCase):
    def test_dataset_annotations(self):
        docs = json.loads((rag.ROOT/'data/documents.json').read_text(encoding='utf-8'))
        ids = {d['id'] for d in docs}
        self.assertEqual(len(ids),len(docs))
        labels = json.loads((rag.ROOT/'data/test_queries.json').read_text(encoding='utf-8'))
        current = {d['id'] for d in docs if d['status']=='current'}
        for q in labels:
            self.assertTrue(set(q['relevant_ids'])<=current)

    def test_remote_request_response(self):
        docs = [{'id':'sample','title':'Test policy','text':'The window is eight hours.'}]
        def handler(request):
            body = json.loads(request.content)
            self.assertEqual(body['model'],'test-deployment')
            self.assertIn('eight hours',body['messages'][1]['content'])
            self.assertIn('How long?',body['messages'][1]['content'])
            self.assertEqual(request.headers['api-key'],'fake-test-key')
            return httpx.Response(200,json={'choices':[{'message':{'content':'Eight hours [sample].'}}]})
        client = httpx.Client(transport=httpx.MockTransport(handler))
        env = {'RAG_CHAT_URL':'https://example.test/chat/completions','RAG_CHAT_MODEL':'test-deployment','RAG_CHAT_KEY':'fake-test-key','RAG_KEY_HEADER':'api-key'}
        with patch.dict(os.environ,env,clear=True), patch.object(rag.httpx,'Client',return_value=client):
            self.assertEqual(rag.generate('How long?',docs),'Eight hours [sample].')

    def test_insecure_remote_url_rejected(self):
        with patch.dict(os.environ,{'RAG_CHAT_URL':'http://example.test/api','RAG_CHAT_MODEL':'test'},clear=True):
            with self.assertRaises(ValueError):
                rag.generate('Question',[])


if __name__=='__main__':
    unittest.main()
