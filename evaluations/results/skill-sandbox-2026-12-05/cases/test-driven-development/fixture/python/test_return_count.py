import unittest
from job_store import charge
class ReturnCountTests(unittest.TestCase):
    def test_repeated_id_returns_unchanged_count(self):
        charged=[]
        self.assertEqual(charge("r1",charged),1)
        self.assertEqual(charge("r1",charged),1)
