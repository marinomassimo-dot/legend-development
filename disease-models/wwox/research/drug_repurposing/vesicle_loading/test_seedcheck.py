"""Regression for honest partial replay reporting. Uses disposable files only."""
from pathlib import Path
import tempfile,unittest
from seedcheck import verify
from common import digest
class AlignmentCoverage(unittest.TestCase):
    def test_partial_and_corrupt(self):
        with tempfile.TemporaryDirectory() as name:
            folder=Path(name)
            a=folder/'1_0.tsv';a.write_text('first\n')
            b=folder/'2_0.tsv';b.write_text('second\n')
            path=folder/'audit.tsv'
            header='id\tsat\tsha256\n'
            row=f'1\t0\t{digest(a)}\n'
            path.write_text(header+row+f'2\t0\t{digest(b)}\n')
            self.assertEqual(verify(path,folder),(['1_0','2_0'],[]))
            b.rename(b.with_suffix('.partial'))
            self.assertEqual(verify(path,folder),(['1_0'],['2_0']))
            b.write_text('different\n')
            with self.assertRaisesRegex(ValueError,'block differs'):
                verify(path,folder)
            path.write_text(header+row*2)
            with self.assertRaisesRegex(ValueError,'duplicate'):
                verify(path,folder)
if __name__=='__main__':unittest.main(verbosity=2)
