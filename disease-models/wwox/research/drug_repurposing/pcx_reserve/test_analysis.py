import unittest
from pathlib import Path
import csv

def table(name,**kw):
    with Path(__file__).with_name(name+'.tsv').open() as f:
        return [r for r in csv.DictReader(f,delimiter='\t') if all(r[k]==v for k,v in kw.items())]

class Check(unittest.TestCase):
    def test_rates(self):
        for r in table('components'):
            t='matched' if r['model'] in ('final','balance') else 'relaxed'
            a,=table(t,gate='ast',model=r['model'],gene=r['gene'])
            self.assertAlmostEqual(float(r['ratio']),float(a['ratio']),5)
    def test_transfer(self):
        def rates(m):return {r['gene']:float(r['ratio']) for r in table('transfer',model=m)}
        x,y=rates('final'),rates('one')
        self.assertLess(x['Mpc2'],1)
        self.assertGreater(y['Mpc2'],1)
        for v in x,y:
            self.assertLess(max(v['Mpc1'],v['Slc38a3']),1)
            self.assertGreater(min(v['Pcx'],v['Slc38a1'],v['Slc1a3'],v['Gfap']),1)
    def test_scope(self):
        for model in ['Syn_C','Syn_H','W15']:
            v,=table('ratios',model=model,readout='Slc38a3')
            self.assertLess(float(v['omit_high']),1)
            a,=table('handoff',model=model,panel='astro8')
            self.assertEqual(float(a['ratio'])>1,model=='Syn_H')
    def test_bounds(self):
        for r in table('bounds'):
            self.assertAlmostEqual(float(r['break_even_use'])*float(r['assumed_protein']),1)
        for r in table('clients'):
            self.assertAlmostEqual(float(r['relative']),float(r['hlcs'])/float(r['client_ratio']),5)

if __name__=='__main__':
    unittest.main(verbosity=2)
