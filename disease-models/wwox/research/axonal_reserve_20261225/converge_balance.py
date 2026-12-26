"""Reproduce pool arithmetic, sensitivity at fixed substrates and descriptive factorial contrasts."""
from pathlib import Path
from math import sqrt
import argparse
import csv

def table(path):
    with path.open() as f:
        yield from csv.DictReader(f, delimiter='\t')

def save(out, name, headers, rows):
    with (out / ('converge_' + name + '.tsv')).open('w') as f:
        w=csv.writer(f, delimiter='\t', lineterminator='\n')
        w.writerow(headers.split())
        for row in rows:
            w.writerow([round(x,6) if isinstance(x,float) else x for x in row])

def run(out,source):
    rows=[]
    # PMID 41137997 Figure 3 legend and Results, stress test the rounded 15-minute readout.
    for left in [.40,.45,.50]:
        for pool in [1.55,1.60,1.65]:
            lost=3.40*(1-left)
            gained=pool-.66
            gap=lost-gained
            rows.append([left,pool,lost,gained,gained/lost,gap,gap/4.06])
    save(out,'budget','NADx_fraction NADPx NADx_loss NADPx_gain offset net_loss fraction_lost',rows)
    rows=[]
    for r in table(source / 'gclreserve_mouse.tsv'):
        a,b,g,h,q=map(float,[r[k] for k in ('atp_pre','atp_load','gsh_pre','gsh_load','assumed_bound')])
        if a==3 and b in (1,2.7) and g==3 and h in (1,3) and q in (0,1):
            # One-substrate illustration, ATP half saturation in astrocyte lysate (Fig. 5).
            rows.append([a,b,g,h,q,float(r['retained']),b*(2.71+a)/(a*(2.71+b))])
    save(out,'atp','ATP_start ATP_end GSH_start GSH_end GCL_bound GCL_retained kinase_retained',rows)
    for assay in ['rna','chip']:
        data={}
        for r in table(out / ('converge_glia_'+assay+'_folds.tsv')):
            if r['window']!=('0' if assay=='rna' else '2000'):continue
            data[r['gene'],r['state']]=[sqrt(float(r[c+'1'])*float(r[c+'2'])) for c in ('DMSO','SLF')]
        rows=[]
        for gene in sorted({k[0] for k in data}):
            a,b=data[gene,'NT']
            c,d=data[gene,'inflamm']
            if min(a,b,c,d)>0:
                rows.append([gene,a,b,c,d,b/a,d/c,c/a,d/b,(d/c)/(b/a)])
        save(out,'context_'+assay,'gene base treated infl infl_treated SFN_base SFN_infl infl_base infl_SFN interaction_ratio',rows)

if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('out',type=Path)
    p.add_argument('--source',type=Path,default=Path(__file__).parent)
    a=p.parse_args()
    run(a.out,a.source)
