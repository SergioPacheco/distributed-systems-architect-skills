import unittest
from job_store import charge
class ChargeTests(unittest.TestCase):
    def test_repeated_id_is_one_charge(self):
        charged=[]
        charge("r1",charged)
        charge("r1",charged)
        self.assertEqual(charged,["r1"])
    def test_different_ids_charge_independently(self):
        charged=[]
        charge("r1",charged)
        charge("r2",charged)
        self.assertEqual(charged,["r1","r2"])
