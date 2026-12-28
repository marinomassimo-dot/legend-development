import csv
import unittest
from pathlib import Path

def read(name,**filters):
    with Path(__file__).with_name(name+'.tsv').open() as f:
        return [r for r in csv.DictReader(f,delimiter='\t') if all(r[k]==v for k,v in filters.items())]

class Check(unittest.TestCase):
    def test_scales(self):
        for r in read('scenarios'):
            f=float(r['threshold'])
            self.assertAlmostEqual(float(r['synthesis_proxy'])/(1-f+f*float(r['removal_proxy'])),1)
            self.assertEqual(float(r['pool_proxy'])>1,float(r['share'])>f)
    def test_nuclei(self):
        r,=read('oligo',model='state',gene='Aspa')
        self.assertEqual([int(r[x]) for x in 'mass nC nK uC uK hitC hitK'.split()],[12,87,12,187,9,65,4])
        for a in read('dilution',omit_myelin='0'):
            self.assertAlmostEqual(float(a['ratio']),float(read('oligo',model=a['gate'],gene='Aspa')[0]['ratio']),5)
    def test_denominators(self):
        for ctx,n in [('Syn_C',7),('Syn_H',5)]:
            v=read('ratios',model=ctx,readout='Nat8l/Aspa')[0]
            self.assertEqual(int(v['finite']),n)
            self.assertGreater(float(v['omit_low']),1)
            self.assertLess(float(read('ratios',model=ctx,readout='balance_mature')[0]['ratio']),1)
        self.assertEqual(sum(int(v['above_one']) for v in read('sensitivity',model='Syn_C')),0)

if __name__=='__main__':
    unittest.main(verbosity=2)
