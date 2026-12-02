import unittest
from lab import review

class Tests(unittest.TestCase):
    def setUp(self):
        self.dev=("alice","dev","reports","read")
        self.prod=("alice","prod","reports","read")
    def test_scope(self):
        self.assertEqual(review([],[],[self.prod],[],[self.dev])["unapproved"],{self.prod})
    def test_approved(self):
        self.assertTrue(review([],[],[self.prod],[],[self.prod])["accepted"])
    def test_deny(self):
        self.assertEqual(review([],[],[self.prod],[self.prod],[])["granted"],set())
    def test_revoke(self):
        self.assertEqual(review([self.prod],[],[],[],[])["revoked"],{self.prod})
    def test_invalid(self):
        with self.assertRaises(ValueError): review([],[],[("alice","*","reports","read")],[],[])

if __name__ == "__main__":
    unittest.main()
