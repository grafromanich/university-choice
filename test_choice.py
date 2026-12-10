import csv
import unittest
from pathlib import Path
from choice import rank
class MatchingTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        with Path(__file__).with_name("programs.csv").open(encoding="utf-8-sig") as src:
            cls.rows=list(csv.DictReader(src))
        cls.subjects={"русский","математика","информатика"}
    def test_exact_profile_and_filter(self):
        rows=rank(self.rows,[0,5,0,0],self.subjects)
        self.assertEqual(len(rows),3)
        self.assertEqual(rows[0][:2],(100.0,"Прикладная информатика"))
        self.assertEqual(rows[1][0],100.0)
    def test_zero_and_range(self):
        for v in ([0,0,0,0],[-1,0,0,2],[6,0,0,0],[1]):
            with self.assertRaises(ValueError): rank(self.rows,v,self.subjects)
    def test_no_program(self):
        self.assertEqual(rank(self.rows,[1,2,3,4],{"русский"}),[])
    def test_weighted_example(self):
        rows=rank(self.rows,[4,5,1,2],self.subjects)
        self.assertEqual(rows[0][1],"Прикладная информатика")
        self.assertAlmostEqual(rows[0][0],100*49/60)
if __name__=="__main__":unittest.main()
