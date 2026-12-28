"""Offline cross-checks of the committed public tables."""
import csv
import hashlib
from pathlib import Path
import statistics
import unittest

here = Path(__file__).resolve().parent


def read(name):
    with (here/name).open() as f:
        return list(csv.DictReader(f, delimiter='\t'))


class Recovery(unittest.TestCase):
    def test_scenarios_from_original_libraries(self):
        src = '../neuronal_gss/product_samples.tsv'
        self.assertEqual(hashlib.sha256((here/src).read_bytes()).hexdigest(),
                         read('bridge_inputs.tsv')[0]['sha256'])
        samples = read(src)
        scenarios = {(r['contrast'], r['omitted']): r for r in read('addition.tsv')}
        rows = read('omissions.tsv')
        self.assertEqual(len(rows), len(samples)+4)
        for row in rows:
            group, omit = row['contrast'], row['omitted']
            selected = [s for s in samples if s['group']==group and s['sample']!=omit]
            def amount(gene, arm):
                return statistics.mean(float(s[gene]) for s in selected if s['arm']==arm)
            a,b = [amount('Gss-201',k) for k in ('control','loss')]
            c,d = [amount('Gss-203',k) for k in ('control','loss')]
            factor = (a+c)/(b+d)
            self.assertAlmostEqual(b*factor/a, float(row['long_after_pair_reset']))
            add = scenarios[group,omit]
            gap = a+c-b-d
            self.assertAlmostEqual(b+gap*float(add['required_share_in_increment']),a)
            self.assertAlmostEqual(b+gap*a/(a+c),a*float(add['normalized_long_if_new_share_control']))

    def test_rat_identity(self):
        rows = read('rat_assay.tsv')
        self.assertEqual(len({r['transcript'] for r in rows}),3)
        self.assertEqual(len({r['product_sha256'] for r in rows}),1)
        for r in rows:
            self.assertEqual(int(r['end_cDNA'])-int(r['start_cDNA'])+1,247)

    def test_same_nuclei_selection(self):
        rows = {r['match']:r for r in read('conditional.tsv') if
                (r['gene'],r['markers'],r['gate'])==('Gss','2','exc')}
        for k in ('ctrl_n','ko_n','ctrl_UMI','ko_UMI'):
            self.assertEqual(rows['PKCexact'][k],rows['PKCsupport'][k])
        for r in rows.values():
            self.assertAlmostEqual(float(r['ko_CPM'])/float(r['ctrl_CPM']),float(r['ratio']),places=3)


if __name__ == '__main__':
    unittest.main(verbosity=2)
