import unittest
from bounds import *

def read(file):
    with (P/file).open() as f:
        return list(csv.DictReader(f,delimiter='\t'))
class TestMembrane(unittest.TestCase):
    def test_equal_arms(self):
        for r in read('matched.tsv'):
            self.assertLessEqual(int(r['mass']),min(int(r['nK']),int(r['nC'])))
            self.assertEqual(r['ratio']=='NA',int(r['uC'])==0)
            if r['gene']=='Slc13a3' and r['model']=='final' and r['gate']=='ast':
                self.assertEqual((r['uC'],r['uK']),('8','2'))
    def test_coding(self):
        for r in read('weights.tsv'):
            if float(r['shorter_weight'])==1:
                raw,=[a for a in read('bulk.tsv') if a['model']==r['model'] and a['gene']=='Slc13a3_coding' and a['ref']=='none']
                self.assertEqual(raw['ratio'],r['ratio'])
        self.assertEqual([r['length'] for r in read('proteins.tsv')],['600','558'])
    def test_contradiction(self):
        for y,a,b,s in records():
            if s=='infeasible':self.assertGreater(min(a,b),y)
            else:self.assertAlmostEqual(y,(1-s)*a+s*b,places=5)
        self.assertLess(frac(10,1240),.01)
    def test_reference(self):
        a=[float(r['adjusted_ratio']) for r in read('adjustments.tsv') if r['model']=='Syn_C']
        self.assertEqual(len(a),11)
        self.assertLess(max(a),.61)
        self.assertGreater(min(a),.35)
if __name__=='__main__':
    unittest.main(verbosity=2)
