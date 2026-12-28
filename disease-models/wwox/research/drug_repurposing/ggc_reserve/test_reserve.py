"""Public offline checks. Run with the standard library only."""
import csv
from pathlib import Path
import math
import unittest

here=Path(__file__).resolve().parent

def rows(name, **filters):
    with (here/(name+'.tsv')).open() as f:
        return [r for r in csv.DictReader(f,delimiter='\t')
                if all(r[k]==str(v) for k,v in filters.items())]

def one(name,**filters):
    row,=rows(name,**filters)
    return row

def fold(vals):
    return math.exp(sum(map(math.log,vals[2:]))/4-sum(map(math.log,vals[:2]))/2)

class Reserve(unittest.TestCase):
    def test_denominators(self):
        manifest=rows('sra_manifest')
        self.assertEqual(len(manifest),6)
        self.assertEqual(sum(int(r['reads']) for r in manifest),252931601)
        self.assertEqual(sum(int(r['retained']) for r in manifest),12341819)
        for g,tag,value in [('GSS','matches_product',1.124081),('GPX1','all',0.667798),('GPX1','Sec49_TGA',0.614804)]:
            v=[int(one('complete_reads',gene=g,region=tag,run=r['id'])['specific'])/int(r['reads']) for r in manifest]
            self.assertAlmostEqual(fold(v),value,5)
        self.assertEqual(sum(int(r['specific']) for r in rows('complete_reads',gene='GSS',region='only_product_in_99')),8)

    def test_anchors(self):
        r=rows('gss_per_library',width=14,filter='count')
        self.assertEqual([int(v['first_sum']) for v in r],[14,16,13,16,19,10])
        self.assertAlmostEqual(fold([float(v['first_sum'])/float(v['internal_mean']) for v in r]),.745889,5)
        self.assertGreater(float(one('gss_comparison',width=10,filter='q20',feature='start/internal')['leave_max']),1)

    def test_states(self):
        for gate in ('states','clean','precise','immature','unmarked'):
            ratio=lambda g:float(one('states',gate=gate,endpoint=g)['fold'])
            self.assertAlmostEqual(ratio('Gss')/ratio('Chac2'),ratio('Gss/Chac2'),4)
        self.assertEqual(one('states',gate='states',endpoint='Gss')['uK'],'11')
        self.assertLess(float(one('nuclear',gate='state',gene='Gss')['ratio']),1.1)
        self.assertGreater(float(one('nuclear',gate='astro',gene='Gss')['ratio']),3)

    def test_export(self):
        v=rows('shuttle',endpoint='Slc38a3/Glul')
        self.assertEqual(len(v),9)
        self.assertTrue(all(.4<float(r['fold'])<.67 for r in v))
        self.assertTrue(any(float(r['omit_stratum_high'])>=1 for r in v))
        for r in v:
            at=lambda g:float(one('shuttle',gate=r['gate'],endpoint=g)['fold'])
            self.assertAlmostEqual(at('Slc38a3')/at('Glul'),at('Slc38a3/Glul'),5)
        self.assertTrue(all(float(r['predicted'])>.99 for r in rows('age_projection',region='Syn_CTX')))
        self.assertGreater(float(one('adjusted',sample='Syn_HIP',gene='SLC38A3',module='glutamine_synthesis')['ratio']),1)

    def test_mosaic(self):
        m=one('common_drivers',region='Isocortex',match='subclass',rival='Gclm',scale='mouse',gene='Gss')
        self.assertEqual((m['weight'],m['mice'],m['litters']),('86','40','8'))
        self.assertAlmostEqual(float(m['W_NT'])/float(m['alt_NT']),float(m['W_alt']),4)
        for v in rows('pseudo',support='all'):
            m=one('mosaic',population=v['region']+'_Glut',matching='subclass',targeted='Wwox',reference=v['reference'],endpoint=v['gene'])
            self.assertAlmostEqual(float(m['equal_mouse' if v['scale']=='mouse' else 'pooled']),float(v['observed']),4)
        for r in rows('pseudo',region='HIP',gene='Gpx1',support='min2x'):
            self.assertLess(float(r['pseudo025']),float(r['observed']))
            self.assertLess(float(r['observed']),float(r['pseudo975']))

    def test_bounds(self):
        for r in rows('offset'):
            self.assertAlmostEqual(float(r['RNA'])*float(r['translation_times_half_life_for_equal_protein']),1,5)
        for r in rows('capacity'):
            self.assertLess(float(r['two_x_ref']),float(r['ceiling']))
            self.assertEqual(bool(r['final_vs_reference']),bool(int(r['attainable_at_finite_substrate'])))
        for r in rows('repeat'):
            self.assertAlmostEqual(float(r['pulses'])*float(r['upper_fixed_load_per_pulse_from_one_pair'])-float(r['restored_pairs_before_last']),1,5)
        self.assertAlmostEqual(float(one('thiols',group='mouse_brain')['GC_to_GSH_pct']),100*.26/24.2,5)

    def test_energy_units(self):
        r=one('energy',GSH_umol_g_h=0.06,Pi_ATP_umol_g_min=9.7,direct_fraction=1.0,GSH_rate_x=1)
        self.assertAlmostEqual(float(r['pct_of_Pi_ATP']),100*.06/60/9.7,7)
        self.assertEqual(float(r['multiplier_for_one_pct']),97)
        for t in rows('routes'):
            self.assertAlmostEqual(float(t['ATP_spared_vs_two']),float(t['intact_GSS'])-float(t['cyclotransfer_and_recovery']))
        self.assertEqual(float(one('time',seconds=60,deficit_fraction=0.01,turnover_umol_g_h=0.06)['multiple_of_turnover_to_replace_deficit']),8)

    def test_cell_partitions(self):
        for arm,n,both in [('C',3182,8),('K',2920,2)]:
            for gate in ['base','loose','strict','blind']:
                r=rows('alloc',pool=arm,gate=gate,gene='Oplah')
                self.assertEqual(sum(int(t['nuclei']) for t in r if t['class']!='all'),n)
                self.assertEqual(sum(int(t['umi']) for t in r if t['class']!='all'),int(next(t for t in r if t['class']=='all')['umi']))
                z=one('co_detect',pool=arm,gate=gate,x='Ggct',y='Oplah',**{'class':'all'})
                self.assertEqual(int(z['seen_both']),both)

if __name__=='__main__':
    unittest.main(verbosity=2)
