import unittest
from apps.long_text import split_long_text

class LongTextSplitterTests(unittest.TestCase):
    def test_empty(self):
        self.assertEqual(split_long_text('   '), [])
    def test_limits_and_order(self):
        text = 'Đây là câu thứ nhất. Đây là câu thứ hai. ' * 80
        chunks = split_long_text(text, max_chars=120, min_chars=20)
        self.assertTrue(chunks)
        self.assertTrue(all(0 < len(c) <= 120 for c in chunks))
        self.assertEqual(' '.join(chunks), ' '.join(text.split()))
    def test_long_token(self):
        chunks = split_long_text('x' * 250, max_chars=100, min_chars=20)
        self.assertEqual([100, 100, 50], [len(c) for c in chunks])
    def test_validation(self):
        with self.assertRaises(ValueError): split_long_text('abc', max_chars=0)

if __name__ == '__main__':
    unittest.main()
