"""Orthogonal check prompted by the OXR1 result, before looking at this module."""
from tools_vt import *
import extend,confirm,prepare,paired
import numpy as np
wanted='Vps35 Vps29 Vps26a Vps26b Vps35l Vps26c Commd1 Snx27 Snx3 Rab7 Rab35 Vps18 Vps39 Sorl1 Igf2r Gria1 Gria2 Gria3 Gria4 Gabra1 Gabrb2 Gabrg2 Gphn Arf6 Cyth2 Arf1 Lamp1 Lamp2 Ctsd Atp6v0d1'.split()
def main(p,prev,mix,d,op):
    extra=[k for k in wanted if k not in prepare.features]
    assert len(set(extra))==len(extra)
    if op=='fetch':
        extend.extra=extra
        extend.download(p,prev,mix)
        return
    selected=[k for k in extra if any((v/(k+'.bin')).exists()for v in (p,prev,mix))]
    assert len(selected)>=len(extra)-2
    from tempfile import TemporaryDirectory
    import contextlib
    prior=Path.cwd()
    with TemporaryDirectory(dir=d)as hold,contextlib.chdir(hold):
        cut=len(prepare.features);prepare.features.extend(selected)
        prepare.encode(p,prev,mix,Path(hold))
        paired.measures[cut:cut]=selected
        pool=paired.Collection(Path(hold)/'mix.npz')
        paired.paired(pool)
        for f in ('paired','paired_means','paired_units','mix_sources'):
            file=f+'.tsv'
            old=(prior/file).read_text().splitlines();header,*values=Path(file).read_text().splitlines()
            if f in ('paired','paired_means','mix_sources'):
                keep=8 if f=='paired'else 2 if f=='paired_means'else 0
                select=lambda r:r.split('\t')[keep].removesuffix('.bin')in selected
                assert [header]+[r for r in values if not select(r)]==old
                (prior/('traffic_'+file)).write_text('\n'.join([header]+[r for r in values if select(r)])+'\n')
            else:assert [header]+values==old
if __name__=='__main__':main(*map(Path,sys.argv[1:5]),sys.argv[5])
