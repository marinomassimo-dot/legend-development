"""Illustrative bounds, no fitted neuronal kinetics or tissue mixture."""
import csv
from membrane import e,P

def frac(x,km):
    return x/(x+km)
def source_share(total,parenchyma,border):
    if border==parenchyma:return None
    share=(parenchyma-total)/(parenchyma-border)
    return share if 0<=share<=1 else None
def records():
    with (P/'bulk.tsv').open() as f:
        y,=[float(r['ratio']) for r in csv.DictReader(f,delimiter='\t') if r['gene']=='Slc13a3_coding' and r['model']=='Syn_C' and r['ref']=='none']
    with (P/'adjustments.tsv').open() as f:
        z={r['panel']:float(r['panel_ratio']) for r in csv.DictReader(f,delimiter='\t') if r['model']=='Syn_C'}
    for a in [1,z['astro8']]:
        for b in [0,.10,.25,.35,z['arachnoid'],z['barrier'],z['mesenchyme']]:
            s=source_share(y,a,b)
            yield [y,a,b,'infeasible' if s is None else round(s,6)]
if __name__=='__main__':
    e.save('mixture','total assumed_parenchymal_ratio assumed_border_ratio required_control_border_share',records())
    e.save('scale','external_uM apparent_half_uM fractional_signal_percent',
           [[x,k,round(100*frac(x,k),6)] for x in [2.1,5,10,100] for k in [1240,1650]])
