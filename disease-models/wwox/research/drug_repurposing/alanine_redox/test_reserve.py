import unittest
from reserve import *
from separate import rescue
from entry_sweep import peak
class Test(unittest.TestCase):
 def test_grid(self):
    a=np.genfromtxt(P/'peaks.tsv',names=True,delimiter='\t')
    self.assertEqual(len(a),2048)
    for k in ['fix','fix_pyr','fix_low','fix_nadhfree']:
        np.testing.assert_array_equal(a[k][::2],a[k][1::2])
    for i in [0,401,1330,2047]:
        c=replace(CASES['mpc_low'],**dict(zip(AXES,GRID[i])))
        self.assertAlmostEqual(peak(c,'fix',.4),a['fix'][i],6)
        self.assertAlmostEqual(peak(c,'fix',0),peak(c,'fix_pyr',0),6)
        self.assertEqual(rescue(c,'coupled',.3),a['fix'][i]<=2.5+1e-6)
 def test_derived(self):
    for name in ['controls','cross','burden','pools','joint','entry_grid']:
        self.assertGreater((P/(name+'.tsv')).stat().st_size,100)
    z=np.genfromtxt(P/'entry_grid.tsv',names=True,delimiter='\t')
    self.assertTrue((z['ala']-z['pyr']==z['ala_only']-z['pyr_only']).all())
    self.assertTrue((z['n_unique']==1024).all())
 def test_links(self):
    import json
    ids={json.loads(f.read_text())['id'] for folder in [P,P.parent/'alanine_gpt2',P.parent/'astro_carbon'] for f in folder.glob('*.finding.json')}
    for f in P.glob('*.finding.json'):
        for link in json.loads(f.read_text())['related']:self.assertIn(link.split(':')[1],ids)
if __name__=='__main__':unittest.main(verbosity=2)
