import unittest
from lab import review, decision

class MatrixTests(unittest.TestCase):
    def test_both_regressions(self):
        dev=("read","bucket","dev")
        prod=("write","bucket","prod")
        self.assertEqual(review([("allow",*dev)],[("allow",*prod)],[(dev,"allow"),(prod,"deny")]),
                         [(dev,"regression","missing_access"),(prod,"regression","excess_access")])
    def test_existing_violation(self):
        scope=("read","bucket","dev")
        self.assertEqual(review([],[],[(scope,"allow")]),[(scope,"existing_violation","missing_access")])
    def test_deny_precedence(self):
        scope=("read","bucket","dev")
        self.assertEqual(decision([("allow",*scope),("deny",*scope)],scope),"deny")
    def test_unrelated(self):
        self.assertEqual(decision([("allow","read","bucket","prod")],("read","bucket","dev")),"deny")

if __name__ == "__main__":
    unittest.main()
