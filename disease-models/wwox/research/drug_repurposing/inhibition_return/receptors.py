"""Re-use frozen comparisons for a separate postsynaptic localization question."""
import csv,sys
from pathlib import Path
import numpy as np
import expression as ex
import perturb as mo
from synphys import write


def run(cache):
    ex.modules.update(receptor='Gabra1 Gabrb2 Gabrg2',complex='Lhfpl4 Nlgn2 Gabrg2',anchor='Gabra2 Arhgef9 Gphn')
    ex.focus='Wwox Lhfpl4 Nlgn2 Gabra1 Gabrb2 Gabrg2 Gabra2 Arhgef9 Gphn'.split()
    ex.targets.update(ex.focus)
    def save(name,h,rows):
        write('receptor_'+name,h,rows)
    ex.write=mo.write=save
    joint=[]
    def record(label,st,mt,arm,w,m):
        mask=w>0
        genes=ex.modules['complex'].split()
        hits=sum((m[k]>0).astype(int) for k in genes)
        joint.append([label,st,mt,arm,int(mask.sum()),float(w.sum()),*[int(((m[k]>0)&mask).sum()) for k in genes],
                      int(((hits==3)&mask).sum()),float(w@(hits==3)/w.sum())])
    def p17(cell,strict,match,pairs):
        for arm,(w,m) in zip(('control','loss'),pairs):record(cell,int(strict),match,arm,w,m)
    def adult(site,bins,groups,w,cols):
        for arm,ix in zip(mo.NAMES,groups):
            v=np.zeros(len(w));v[ix]=w[ix]
            record(site,bins,'mosaic',arm,v,cols)
    ex.bulk(['unit','neuron','receptor'])
    ex.nuclei(['depth','neuron','receptor'],p17)
    assert ex.files=={r['file']:r['sha256'] for r in csv.DictReader(open(ex.P.parent/'astro_carbon/inputs.tsv'),delimiter='\t')}
    mo.compare(cache,'synaptic.sha256',['unit','neuron','receptor'],adult)
    save('joint','gate strict_or_bins match arm n weight Lhfpl4 Nlgn2 Gabrg2 all_three weighted_fraction',joint)


if __name__=='__main__':run(Path(sys.argv[2]))
