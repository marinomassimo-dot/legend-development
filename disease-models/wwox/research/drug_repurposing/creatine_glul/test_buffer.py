import unittest
from buffer import *
from output import output
from gradients import relative
class Tests(unittest.TestCase):
 def test_stores(self):
    for tag in ('intact','mpc_low'):
        d=np.genfromtxt(P/(tag+'.tsv'),names=True,delimiter='\t')
        z=np.genfromtxt(P/('output_'+tag+'.tsv'),names=True,delimiter='\t')
        for k,r in [('baseline','no'),('one','one'),('half','half'),('two','two')]:
            np.testing.assert_array_equal(z[k]>=.15-1e-6,d[r]>=8-1e-6)
        for k,r in [('high0','no'),('high1','one')]:
            np.testing.assert_array_equal(z[k]>=.15-1e-6,d[r]>=9-1e-6)
        self.assertTrue((d['one']+1e-6>=d['no']).all())
        self.assertTrue((d['one']-d['no']<1.00001).all())
        self.assertTrue((d['borrow']+1e-6>=d['one']).all())
        np.testing.assert_array_equal(z['baseline']>=.15-1e-6,z['one']>=.15-1e-6)
 def test_aggregate(self):
    for i in [1,26,41,134,251,729,911]:
        x=GRID[2*i]
        c=replace(CASES['intact'],**dict(zip(AXES,x)))
        args=setup(c)
        # CK is deliberately equivalent to an ideal energy store in this model.
        self.assertAlmostEqual(output(args,0,1),output(args,1,0))
        v=output(args,1,1)
        self.assertAlmostEqual(min(v,.1),output(args,1,1,8,1.1))
        obj,U,z,A,y,b,k=args
        np.testing.assert_allclose(A[:,-4:].sum(axis=0),[0,0,0,1])
 def test_transfer(self):
    self.assertAlmostEqual(relative(.8,1.25,0),1)
    self.assertLess(relative(.8,1.1,0),1)
    self.assertGreater(relative(.8,1.1,.1),1)
 def test_rna(self):
    with (P/'pools.tsv').open() as f:
        m={r['group']:r for r in csv.DictReader(f,delimiter='\t') if r['gate']=='full'}
    self.assertAlmostEqual(float(m['export/Glul']['ratio']),float(m['both_exporters']['ratio'])/float(m['Glul']['ratio']),4)
    self.assertEqual(float(m['Slc38a5']['umi_L']),0)
if __name__=='__main__':unittest.main(verbosity=2)
