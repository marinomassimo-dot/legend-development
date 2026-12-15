import io
import tempfile
import unittest
from gene_compass import compare, main, INPUT


class CompassTest(unittest.TestCase):
    def test_silencing_reference(self):
        r = compare(-2, 5, 3, 3, 3)
        self.assertEqual((r['treated_gap'], r['interaction'], r['distance_gain']), (0, 2, 0))

    def test_overshoot(self):
        r = compare(-1, 3, 3, 2, 5)
        self.assertEqual((r['distance_gain'], r['crosses']), (-1, 1))

    def test_high_marker_and_opposite_baseline(self):
        self.assertEqual(compare(1, 1, 1, 2, 1.5)['distance_gain'], .5)
        self.assertFalse(compare(1, 2, 2, 1, 2)['concordant'])

    def test_bad_values_and_duplicate_genes(self):
        with self.assertRaises(ValueError):
            compare(1, 1, float('nan'), 2, 1)
        with tempfile.NamedTemporaryFile(mode='w+') as f:
            f.write('\t'.join(INPUT)+'\n'+('X\t1\t1\t1\t1\t1\n'*2))
            f.flush()
            with self.assertRaises(ValueError):
                main(f.name, io.StringIO())


if __name__ == '__main__':
    unittest.main(verbosity=2)
