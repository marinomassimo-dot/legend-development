"""Integrity checks on frozen results. No public downloads needed."""
import unittest
from pathlib import Path
import csv


def read(name):
    with (Path(__file__).parent / (name+'.tsv')).open(encoding='utf-8') as f:
        return list(csv.DictReader(f, delimiter='\t'))


class ContextTest(unittest.TestCase):
    def test_strata(self):
        rows=read('contrasts')
        self.assertEqual(len(rows),13)
        self.assertEqual([x['context'] for x in rows if x['selective_floor']=='1'], ['Wild-type Medulla'])
        self.assertFalse(any(x['all_omissions_floor']=='1' for x in rows))
        self.assertEqual({x['form'] for x in rows if x['exposure'] in ('parthenolide','disulfiram')},
                         {'PTLCDs','C-beta-LG/DSF'})

    def test_genotype_contrasts(self):
        rows=read('pioglitazone')
        anchors=[x for x in rows if x['marker'] in ('ARC','EGR1','NPTX2')]
        self.assertEqual(len(anchors),12)
        for x in anchors:
            self.assertLess(abs(float(x['residual_WT_vehicle'])),abs(float(x['baseline'])))
            self.assertAlmostEqual(float(x['interaction']), float(x['KO_response'])-float(x['WT_response']),5)
        self.assertFalse({'WWOX','ARC','EGR1','NPTX2'} & {x['gene'] for x in read('signature')})
        self.assertEqual([int(x['at_least_observed']) for x in read('resolution')
                          if x['normalization']=='CPM' and x['region']=='COR'], [1,9])

    def test_secondary(self):
        self.assertEqual(len({x['slug'] for x in read('notes')}),13)
        self.assertEqual(len({x['gsm'] for x in read('miRNA')}),7)
        self.assertEqual({x['gene'] for x in read('biotin')},{'NOS1','BDNF'})
        self.assertEqual([r['log2_ratio'] for r in read('riboflavin')
                          if r['gene']=='NPTX2' and r['table']=='3'],['not_listed'])
        self.assertEqual(sum(r['gene'] in ('Arc','Egr1','Nptx2') and float(r['author_log2FC'])>1
                             for r in read('four_ap')),3)


if __name__=='__main__':
    unittest.main(verbosity=2)
