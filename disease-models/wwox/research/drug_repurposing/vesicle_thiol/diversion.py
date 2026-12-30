"""Use the exact original triplets, adding genes without letting new measurements affect selection."""
from tools_vt import *
import numpy as np
import cells,perturb,expanded
def run(p,cache):
    out=cache/'extra_ox'
    out.mkdir(exist_ok=True)
    loc=out/'mosaic'
    if not loc.exists():loc.symlink_to((cache/'mosaic').resolve(),target_is_directory=True)
    g=expanded.extra+'Wwox Pvalb Kcnc1 Kcnc2 G6pdx Pgd Gsr Gclc Gclm Gss Gpx1 Glrx3 Prdx2 Txn1 Txnrd1'.split()
    assert len(set(g))==len(g)
    cells.glist=perturb.glist=perturb.selected=g
    cells.write=lambda k,h,rows:write('extended_'+k,h,rows)
    cells.build(p,out)
    with np.load(cache/'three.npz')as base,np.load(out/'three.npz')as other:
        for k in sorted(set(base.files)&set(other.files)):assert np.array_equal(base[k],other[k])
    perturb.write=lambda k,h,rows:write('extended_'+k,h,rows)
    perturb.extra=['Pfkfb3_G6pdx','Pfkfb3_Pgd','Gsr_G6pdx','Gsr_Pgd','Pfkfb3_Fzr1']
    perturb.main(out)
    assert list(tsv('matched_coverage.tsv'))==list(tsv('extended_matched_coverage.tsv'))
    old=load('matched_effects.tsv','subset depth state method feature')
    for key,v in load('extended_matched_effects.tsv','subset depth state method feature').items():
        if key in old:assert old[key]==v,(key,old[key],v)
if __name__=='__main__':run(*map(Path,sys.argv[1:]))
