"""Printed intake references resolve without widening product or amendment scope."""
import unittest
from types import SimpleNamespace
from product_scope import number, resolve


class IntakeReferenceLookupTests(unittest.TestCase):
    def engine(self):
        docs = [dict(id=key, circular_number=ref, series=product,
                     product_memberships=[product], availability=status,
                     subject=ref, issue_date='2026-11-11')
                for key, ref, product, status in [
                    ('base', 'OC 042', 'UPI', 'converted'),
                    ('amendment', 'Circular No. 42D', 'UPI', 'converted'),
                    ('other', '42', 'RuPay', 'converted'),
                    ('withdrawn', 'OC 43', 'UPI', 'cancelled')]]
        return SimpleNamespace(docs=docs, by_id={d['id']:d for d in docs},
            eligible=lambda d, series, cutoff: (not series or series in d['product_memberships'])
                and (not cutoff or d['issue_date'] <= cutoff))

    def test_printed_labels_are_equivalent(self):
        for value in ('42D', '0042d', 'OC42D', 'OC 42D', 'OC-42D',
                      'OC\u201342D', 'OC No. 42D', 'Circular no. 42D'):
            with self.subTest(value=value): self.assertEqual(number(value), '42D')

    def test_compound_identifiers_are_not_reinterpreted(self):
        for value in ('OC 42/2026', 'NPCI/UPI/42', 'OC 42 and 43', '42 D', '42.1'):
            self.assertEqual(number(value), value.upper())

    def test_exact_reference_keeps_suffix_and_product(self):
        engine = self.engine()
        for ref, expected in [('42', ['base']), ('42D', ['amendment']), ('42F', [])]:
            with self.subTest(ref=ref):
                result = resolve(engine, '', [ref], 'UPI', '', '')
                self.assertEqual(result['requested'], expected)

    def test_product_ambiguity_is_preserved(self):
        result = resolve(self.engine(), '', ['42'], '', '', '')
        self.assertEqual(result['requested'], [])
        self.assertEqual({d['id'] for d in result['ambiguous']}, {'base', 'other'})

    def test_unavailable_and_date_filters_are_preserved(self):
        for ref, cutoff in [('43', ''), ('42', '2026-01-01')]:
            result = resolve(self.engine(), '', [ref], 'UPI', cutoff, '')
            self.assertEqual(result['requested'], [])
            self.assertEqual(result['missing'], [ref])
