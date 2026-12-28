import unittest
from mass_balance import rows
from entry import P,csv

class Entry(unittest.TestCase):
    def test_bounds(self):
        r=list(rows())
        self.assertEqual([x[2] for x in r[::4]],[1,2,3,4])
        self.assertEqual(r[9][-1],r[10][-1])
        self.assertEqual(len(set(x[-1] for x in r[-4:])),4)

    def test_support(self):
        with (P/'cells.tsv').open() as f:
            a={(r['gate'],r['model'],r['gene']):r for r in csv.DictReader(f,delimiter='\t')}
        for r in a.values():
            self.assertLessEqual(int(r['mass']),min(int(r['nC']),int(r['nK'])))
            self.assertEqual(r['ratio']=='NA',int(r['uC'])==0)
        self.assertEqual(a['ex','final','Gss']['ratio'],'0.39379')
        self.assertEqual(a['ast','noTtr','Gss']['ratio'],'NA')
        self.assertNotIn(('inh','strict','Gss'),a)
        self.assertEqual(a['ast','final','Slc15a2']['uK'],'70')

    def test_human(self):
        with (P/'organoids.tsv').open() as f:
            for r in csv.DictReader(f,delimiter='\t'):
                self.assertAlmostEqual(float(r['ratio'])*sum(float(r['cwt'+j]) for j in '12')/2,
                                       sum(float(r['cko'+j]) for j in '1234')/4,delta=.003)

if __name__=='__main__':
    unittest.main(verbosity=2)
