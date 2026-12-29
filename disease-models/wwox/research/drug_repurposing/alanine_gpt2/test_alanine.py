"""Small checks against the previous study and new counterfactuals."""
import unittest
from twins import joint
from paired import matched
from exchange import fixed
from challenge import *
def read(name):
    with (P/(name+'.tsv')).open() as f:return list(csv.DictReader(f,delimiter='\t'))
class Test(unittest.TestCase):
    def test_baseline(self):
        for tag in ('mpc_low','mpc_off'):
            rows=read('conditional_'+tag)
            self.assertEqual(len(rows),16)
            d={r['constraint']:int(r['feasible']) for r in rows}
            for f,m in [('base','background'),('alanine','forward')]:
                x,=[r for r in read('../astro_carbon/repeat_extra') if r['capacity']==tag and r['fuel']==f and r['vs']=='base' and r['subset']=='all']
                self.assertEqual(int(x['paid_meets8']),d[m])
            self.assertEqual(d['carbon_no_oxidation'],d['background_no_oxidation'])
            self.assertEqual(d['no_forward'],d['background_no_forward'])
    def test_coverage(self):
        for name in ['paired','exchange']:
            for r in read(name):
                self.assertEqual(sum(int(v) for k,v in r.items() if k in ['alanine_only','pyruvate_only','closed_only','transient_only','both','neither']),2048)
        self.assertEqual(len(read('rival')),8)
    def test_overlap(self):
        r,=[r for r in read('exchange') if r['capacity']=='mpc_low' and r['entry']=='0.4' and r['release']=='0.1']
        self.assertEqual(len(read('twins')),len(GRID))
        self.assertEqual(sum(int(s['both']) for s in read('twins')),int(r['both']))
        for i in [0,256,1023,1451,1950,2047]:
            c=replace(CASES['mpc_low'],**dict(zip(AXES,GRID[i])))
            self.assertEqual(joint(c),bool(int(read('twins')[i]['both'])))
            self.assertEqual(fixed(c,0,.4),matched(c,False,False))
    def test_umi(self):
        ref={(r['policy'],r['class'],r['gene']):r['ratio'] for r in read('../astro_carbon/feedback')}
        for r in read('nuclei'):
            k=(r['gate'],r['cell'],r['gene'])
            if r['denominator']=='depth' and k in ref:self.assertEqual(r['ratio'],ref[k])
        for r in read('coincidence'):
            self.assertLessEqual(int(r['both']),min(int(r['gpt2']),int(r['glud1'])))
if __name__=='__main__':unittest.main(verbosity=2)
