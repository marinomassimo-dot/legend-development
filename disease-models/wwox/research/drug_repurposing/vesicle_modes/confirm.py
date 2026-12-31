"""Use new regulatory vectors. Preserve original clinical-independent group filtering and matches."""
from extend import *
import paired,prepare,sys,tempfile,os
def run(p,prev,mix,d):
    prior=Path.cwd()
    with tempfile.TemporaryDirectory(dir=d)as hold:
        os.chdir(hold)
        prepare.features.extend(extra)
        prepare.encode(p,prev,mix,Path(hold))
        paired.measures[44:44]=extra
        pool=paired.Collection(Path(hold)/'mix.npz')
        paired.paired(pool)
        for f in ('paired','paired_means','paired_units','mix_sources'):
            file=f+'.tsv'
            old=(prior/file).read_text().splitlines();header,*values=Path(file).read_text().splitlines()
            if f in ('paired','paired_means','mix_sources'):
                keep=8 if f=='paired'else 2 if f=='paired_means'else 0
                select=lambda r:r.split('\t')[keep].removesuffix('.bin')in extra
                assert [header]+[r for r in values if not select(r)]==old
                (prior/('tldc_'+file)).write_text('\n'.join([header]+[r for r in values if select(r)])+'\n')
            else:assert [header]+values==old
if __name__=='__main__':run(*map(Path,sys.argv[1:]))
