import unittest
from npci_monitor import attach_library_status


class LibraryStatusTests(unittest.TestCase):
    def test_exact_url_and_product_match_not_number_family(self):
        docs=[dict(id='a',source_pdf='https://www.npci.org.in/uploads/115D.pdf',series='UPI',availability='converted'),
              dict(id='b',source_pdf='https://www.npci.org.in/uploads/115.pdf',series='UPI',availability='converted')]
        rows=[dict(product='upi',file_url=d['source_pdf'],section='circulars',availability='public_pdf') for d in docs]
        rows[0]['section']='cancelled'
        attach_library_status(rows,docs,{'a','b'},{'a'})
        self.assertEqual([r['library_status'] for r in rows],['withdrawn','indexed'])
        self.assertEqual(rows[1]['library_document_ids'],['b'])
        rows[1]['product']='rupay'
        attach_library_status(rows,docs,{'a','b'})
        self.assertEqual(rows[1]['library_status'],'not_indexed')

    def test_discovery_does_not_imply_searchable_text(self):
        docs=[dict(id='scan',source_pdf='https://www.npci.org.in/uploads/scan.pdf',product_memberships=['UPI'],availability='needs_source_review')]
        rows=[dict(product='upi',file_url=d['source_pdf'],section='circulars',availability='public_pdf') for d in docs]
        rows += [dict(product='upi',file_url='',section='circulars',availability='unavailable'),
                 dict(product='upi',file_url='https://www.npci.org.in/uploads/new.pdf',section='circulars',availability='public_pdf')]
        attach_library_status(rows,docs,set())
        self.assertEqual([r['library_status'] for r in rows],['needs_review','unavailable','not_indexed'])
        docs[0]['availability']='converted'
        attach_library_status(rows,docs,set())
        self.assertEqual(rows[0]['library_status'],'needs_review')
        attach_library_status(rows,docs,{'scan'})
        self.assertEqual(rows[0]['library_status'],'indexed')
        rows[0]['section']='unclassified'
        attach_library_status(rows,docs,{'scan'})
        self.assertEqual(rows[0]['library_status'],'section_unverified')
