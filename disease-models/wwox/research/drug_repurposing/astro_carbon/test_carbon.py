"""Small invariant and saved-results tests. Run with NumPy and SciPy."""
import csv,unittest,math
from pathlib import Path
from dataclasses import replace
import numpy as np
from scipy.optimize import linprog
import network as n
import repeat as r
import threshold as t
from capture import solve as uptake
from sharing import alternatives
P=Path(__file__).parent

def read(name,**kwargs):
    with open(P/(name+'.tsv')) as f:
        return [v for v in csv.DictReader(f,delimiter='\t') if all(v[k]==str(x) for k,x in kwargs.items())]

class Capacity(unittest.TestCase):
    def test_elements(self):
        for fuel in t.arms:
            cols,_,ext=n.build(n.Case(),fuel)
            for name in set(cols)-ext:
                for i in [0,1]:
                    self.assertEqual(sum(d*n.atoms[m][i] for m,d in cols[name].items() if m in n.atoms),0,name)
    def test_no_free_energy(self):
        for fuel in t.arms:
            k,A,b,resp=n.matrix(n.Case(work=0,malic=1,shunt=1),fuel)
            for key in ('glucose','capture','entry'):b[k.index(key)]=(0,0)
            z=np.zeros(len(k));z[k.index('work')]=-1
            q=linprog(z,A_eq=A,b_eq=np.zeros(len(A)),bounds=b)
            self.assertTrue(q.success)
            self.assertAlmostEqual(q.fun,0)
    def test_closed_pc(self):
        c=n.Case(pc=0)
        for fuel in ('alanine','base','C8','BHB'):
            self.assertIsNone(n.solve(c,fuel,'entry',1.2))
        for fuel in ('malate','AKG','citrate','C7'):
            v=n.solve(c,fuel,'entry',1.2)
            self.assertAlmostEqual(v['entry'],.2)
        for field in ('mut','pcc'):
            self.assertIsNone(n.solve(replace(c,**{field:0}),'C7','entry',1.2))
    def test_ipm(self):
        for c in r.CASES.values():
            for f in ('alanine','C7','malate','BHB'):
                for mode in ('carbon','both'):
                    a,b=[t.minimum(c,f,.15,0,mode,m) for m in ['highs-ipm','highs-ds']]
                    np.testing.assert_allclose(a,b,rtol=0,atol=2e-6,equal_nan=True)
    def test_gaba(self):
        for c in r.CASES.values():
            for f in t.arms:
                self.assertEqual(uptake(c,f,'glutamate'),r.supports(c,f)[1]>=8-1e-6)
                for k in ('twenty','twoNa','added'):uptake(c,f,k)
    def test_comparison(self):
        c=n.Case(mpc=.25,pc=0,mut=0)
        for f in t.arms:
            a,b=r.supports(c,f)
            self.assertTrue(math.isnan(b) or a+1e-6>=b)
        self.assertIsNone(r.periods(n.Case(glncap=1),'C7',.15,.05,True,False))
    def test_stored(self):
        standard={(v['capacity'],v['fuel']):int(v['paid8']) for v in read('delivery',subset='all',policy='standard')}
        self.assertEqual(len(standard),40)
        for v in read('repeat_extra',subset='all',vs='base'):
            if (v['capacity'],v['fuel']) in standard:
                self.assertEqual(standard[v['capacity'],v['fuel']],int(v['paid_meets8']))
        for file in ('mut','both','carbon'):
            choices,arms=t.modes[file]
            data=read('threshold_'+file,subset='all')
            self.assertEqual(len(data),len(t.scans)*len(choices)*len(arms))
            for v in data:
                key=v['capacity'],v['fuel']
                if v['extra']=='0.15' and v['bank']=='0.0' and key in standard:
                    self.assertEqual(int(v['feasible']),standard[key])
            for v in read('pairs_'+file):
                self.assertEqual(sum(int(v[k]) for k in ['lower','higher','equal']),int(v['both']))
        data=read('capture',subset='all')
        self.assertEqual(len(data),240)
        for v in data:
            self.assertEqual(int(v['glutamate_only']),standard[v['capacity'],v['fuel']])
            self.assertEqual(int(v['sustainable'])-int(v['glutamate_only']),int(v['gain'])-int(v['loss']))
        p=read('patterns')
        self.assertEqual(len(set(x['condition'] for x in p)),15)
        for label in {x['condition'] for x in p}:
            self.assertEqual(sum(int(x['corners']) for x in p if x['condition']==label),2048)
    def test_readouts(self):
        for row in read('matched',gate='ast',model='final'):
            self.assertEqual([int(row[k]) for k in ('mass','nC','nK')],[122,181,159])
        self.assertEqual(sum(int(v['agrees_P28_P7']) for v in read('holdout')),111)
        for v in read('fragility',length=100):
            if v['denominator']=='fixed':continue
            u,=read('contrasts',level='exact',**{k:v[k] for k in ('model','numerator','denominator')})
            self.assertAlmostEqual(float(u['ratio']),float(v['original']),places=5)
        for v in read('peers_1500'):
            self.assertLessEqual(int(v['up'])+int(v['down']),2048)
    def test_paths(self):
        a,b=list(alternatives({'a':('1','+',np.array([1,2,3,7,8])),
                               'b':('1','+',np.array([1,2,3,4,8]))},{'a'},3))
        self.assertEqual(a[1:3],(3,1))
        self.assertAlmostEqual(a[3],2/3)
        self.assertAlmostEqual(b[4],1/3)
    def test_timing(self):
        rows=read('timing')
        self.assertEqual(len(rows),4*8*5)
        for x in rows:
            goal=float(x['extra_active'])+float(x['extra_quiet'])+.05
            self.assertAlmostEqual(goal/(1.25+goal-float(.05)),float(x['net_over_output']),places=5)
            if x['profile']!='pulse':continue
            ref,=read('delivery',capacity=x['condition'],policy='standard',fuel=x['fuel'],subset='all')
            self.assertEqual(x['meets8'],ref['paid8'])
    def test_access(self):
        a=read('access')
        self.assertEqual(len(a),325)
        for v in a:
            self.assertEqual(sum(int(v[k]) for k in ['C7_only','other_only','both','neither']),4096)
            self.assertEqual(sum(int(v[k]) for k in ['C7_lower','other_lower','equal']),int(v['joint_active']))
            if v['C7_access']!=v['other_access'] or v['C7_access']!='1.0':continue
            x,=read('continuum',setting=v['setting'],access='matched',subset='all')
            self.assertEqual(int(v['C7_only'])+int(v['both']),int(x['C7']))
            self.assertEqual(int(v['other_only'])+int(v['both']),int(x[v['other']]))
    def test_redraw(self):
        from continuum import params, settings, assess
        from access import requirement
        for j in [17,199,3051]:
            s=params(settings[j],'carboxylase')
            ref=assess(s)
            for k,f in [(1,'C7'),(3,'C8'),(5,'alanine'),(6,'malate')]:
                self.assertEqual(ref[k],np.isfinite(requirement(s,f)))
    def test_energy(self):
        rows=read('energy')
        self.assertEqual(len(rows),720)
        last={}
        for v in rows:
            k=v['setting'],v['check'],v['fuel']
            self.assertEqual(int(v['feasible'])-int(v['pooled']),int(v['gain'])-int(v['loss']))
            self.assertTrue(last.get(k,0)<=int(v['meets'])<=int(v['feasible']))
            last[k]=int(v['meets'])
        from energy import bound
        for f in ('C7','BHP','malate','C8'):
            cap=bound(r.CASES['pc_low'],f,'out')
            if f=='C8':self.assertFalse(np.isfinite(cap))
            else:self.assertGreater(cap,0)
    def test_exchange(self):
        from reentry import minimum
        rows=read('reentry')
        self.assertEqual(len(rows),48)
        for v in rows:
            self.assertEqual(int(v['feasible'])-int(v['no_import']),int(v['added']))
            self.assertEqual(sum(int(v[k]) for k in ('positive','zero','negative')),int(v['added']))
            if v['constraint']=='net' and v['setting'] in ('pc_low','shared_low'):
                self.assertEqual(int(v['added']),0)
        c=r.CASES['pc_low']
        self.assertGreaterEqual(minimum(c,'C8',False),.2-1e-6)
        self.assertFalse(np.isfinite(minimum(c,'C8',True)))
    def test_adenine(self):
        for g in ['Slc25a5','Atp1a2']:
            v,=read('repair_ratio',gate='line3',mode='full',stage_set='all',numerator='Slc25a4',denominator=g)
            a,=read('feedback',policy='full',**{'class':'astro'},gene='Slc25a4')
            b,=read('feedback',policy='full',**{'class':'astro'},gene=g)
            self.assertAlmostEqual(float(v['ratio']),float(a['ratio'])/float(b['ratio']),places=4)
    def test_capacity_relief(self):
        rows=read('relief')
        self.assertEqual(len(rows),5*8)
        for v in rows:
            self.assertEqual(sum(int(v[k]) for k in ('start','one_suffices','needs_pair','needs_three','still_fails')),512)
            self.assertEqual(int(v['full'])+int(v['still_fails']),512)
            if v['scale']=='1.0':self.assertEqual(v['start'],v['carboxylases'])
            for col,m,e in [('start',0,0),('carrier',1,0),('energy',0,1),('carrier_energy',1,1)]:
                x,=read('anchor',scale=v['scale'],fuel=v['fuel'],carrier=m,energy=e)
                self.assertEqual(x['start'],v[col])
        for v in read('separate'):
            self.assertEqual(sum(int(v[k]) for k in ('start','pc_only','pcc_only','either','needs_both')),int(v['both_restored']))
            x,=read('anchor',**{k:v[k] for k in ('fuel','carrier','energy','scale')})
            self.assertEqual(x['start'],v['start'])
            self.assertEqual(x['both_restored'],v['both_restored'])
if __name__=='__main__':unittest.main(verbosity=2)
