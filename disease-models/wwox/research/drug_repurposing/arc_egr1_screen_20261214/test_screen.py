"""Small independent consistency checks. Run with python3 -B test_screen.py."""
import csv
import unittest
from pathlib import Path

import screen


def read(name):
    with Path(__file__).with_name(name + '.tsv').open(encoding='utf8') as stream:
        return list(csv.DictReader(stream, delimiter='\t'))


class TestScreen(unittest.TestCase):
    def test_reference_resolution_can_exclude_every_possible_drug(self):
        y = dict.fromkeys(screen.PANELS, 0.) | dict(ARC=.5, EGR1=.5, NPTX2=0.)
        shifted = dict(omit_a=y, omit_b=y | dict(NPTX2=.31))
        result = screen.reference_audit(shifted)
        self.assertEqual((result['feasible_band'], result['stable_strict'], result['stable_floor_selective']), (0, 0, 1))
        self.assertEqual(screen.reference_audit(dict(omit_a=y, omit_b=y))['stable_strict'], 1)
        for key, value in dict(ARC=.10, EGR1=.10, NPTX2=-.2, glycolysis=-.2, respiration=-.2,
                               synapse=-.2, other_IEG=.60, ISR=.3, heat=.3).items():
            self.assertFalse(screen.stages(y | {key: value})[3], key)

    def test_real_controls_and_contrasts(self):
        drugs, controls = read('profiles'), read('vehicles')
        self.assertEqual(len({r['gsm'] for r in drugs+controls}), 227)
        self.assertEqual({(r['gsm'],r['compound'],float(r['nominal_uM'])) for r in drugs},
                         {(r['gsm'],r['compound'],float(r['nominal_uM'])) for r in read('exposures')})
        for rows, expected in [(drugs,[41,36,33,8,3]), (controls,[4,4,4,0,0])]:
            self.assertEqual([sum(int(r[key]) for r in rows) for key in
                              ('rise','direction','floors','guarded','selective')], expected)
        audit = read('reference_audit')
        self.assertEqual(len(audit), 218*3)
        self.assertTrue(all(float(r['span']) > .30 and r['stable_strict']=='0' for r in audit))
        self.assertEqual({r['compound'] for r in audit if r['stable_floor_selective']=='1'},
                         {'Ramipril','Ondansetron'})
        self.assertEqual({r['compound'] for r in drugs if r['robust_floor_selective']=='1'}, {'Ramipril'})


if __name__ == '__main__':
    unittest.main(verbosity=2)
