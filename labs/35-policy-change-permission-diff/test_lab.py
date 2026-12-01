from lab import review
import unittest
class Tests(unittest.TestCase):
    def test_diff(self):
        self.assertEqual(review({"read","write"},{"write"},{"read","list"},set()),{"granted":{"list"},"revoked":set(),"retained":{"read"}})
    def test_revoke(self):
        self.assertEqual(review({"read"},set(),{"read"},{"read"})["revoked"],{"read"})
    def test_deny(self):
        self.assertEqual(review(set(),set(),{"write"},{"write"})["granted"],set())
    def test_unchanged(self):
        self.assertEqual(review({"read"},set(),{"read"},set())["granted"],set())

if __name__ == '__main__':
    unittest.main()
