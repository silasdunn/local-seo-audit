import unittest
from audit import analyze
class AuditTests(unittest.TestCase):
    def test_missing(self):
        r=analyze('<img src="x">','http://example.com'); self.assertEqual(r['missing_alt'],1); self.assertTrue(r['recommendations'])
    def test_title(self):
        r=analyze('<title>Local shop</title><h1>Shop</h1><img alt="">','https://example.com'); self.assertEqual(r['title'],'Local shop'); self.assertEqual(r['h1_count'],1); self.assertEqual(r['missing_alt'],0)
if __name__=='__main__': unittest.main()
