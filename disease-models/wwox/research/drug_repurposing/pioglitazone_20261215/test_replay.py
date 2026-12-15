"""Audit preserved decisions against the public tables. Run with Python -B."""
import csv
from pathlib import Path
import unittest

HERE=Path(__file__).resolve().parent


def read(name):
    with (HERE/name).open() as f:
        return list(csv.DictReader(f, delimiter='\t'))


class Decisions(unittest.TestCase):
    def test_denominators(self):
        rows=read('splits.tsv')
        self.assertEqual(len(rows),8)
        for region,size,sign in [('COR',990,1),('HIP',987,-1)]:
            group=[r for r in rows if r['region']==region]
            self.assertEqual(len({(r['select_KO'],r['select_WT']) for r in group}),4)
            self.assertEqual({int(r['universe']) for r in group},{size})
            self.assertTrue(all(sign*float(r['oriented_interaction'])>0 for r in group))

    def test_incomplete_overlap(self):
        rows=read('healthy.tsv')
        self.assertEqual(len(rows),218)
        self.assertEqual(len({r['drug'] for r in rows}),218)
        self.assertFalse(any('riboflavin' in r['drug'].lower() for r in rows))
        self.assertEqual({int(r['high'])+int(r['low']) for r in rows},{930})

    def test_anchor_replay(self):
        old=read('../arc_egr1_screen_20261214/extension13/pioglitazone.tsv')
        anchors={(r['region'],r['marker']):r for r in old if r['normalization']=='CPM' and r['marker'] in ('ARC','EGR1','NPTX2')}
        rows=[r for r in read('transfer.tsv') if (r['region'],r['gene']) in anchors]
        self.assertEqual(len(rows),6)
        for r in rows:
            self.assertEqual(r['signature'],'0')
            self.assertGreater(float(r['distance_gain']),0)
            self.assertEqual(r['drug_shift'],anchors[r['region'],r['gene']]['KO_response'])

    def test_composition(self):
        p=read('pools.tsv')
        self.assertEqual({r['arm'] for r in p},{'ko','ctrl'})
        g={(r['arm'],r['group']):float(r['cpm']) for r in p if r['gene']=='Pparg'}
        self.assertGreater(g['ko','exc'],g['ctrl','exc'])
        self.assertLess(g['ko','inh'],g['ctrl','inh'])


if __name__ == '__main__':
    unittest.main(verbosity=2)
