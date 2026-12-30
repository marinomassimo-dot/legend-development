"""Cross-model checks on V1D. Fold estimates within model only."""
from human_recount import effect
from tools_vt import *
import numpy as np
import fly_rna as fr,perturb
def human():
    d=load('human_unit.tsv','feature run')
    sites=list(tsv('archived_junctions.tsv'))
    runs=[r['run']for r in tsv('archived_counts.tsv')]
    scale=np.array([int(r['reads'])/1e6 for r in tsv('archived_counts.tsv')])
    out=[]
    for col in ['reads','Q20','five_words']:
        def vec(key):return np.array([int(d[key,r][col])for r in runs])
        for r in sites:
            g=r['feature']
            if not g.startswith('ATP6V1D:') or r['complete_paths']=='0':continue
            val=vec(g)
            for ref,x in [('depth',scale),('gene',vec('ATP6V1D'))]:
                z=effect(np.log2(val/x)) if min(val)>0 else None
                out.append([col,g,r['compatible_aa'],ref,*val,*([2**a for a in z[:3]]if z else [None]*3)])
    write('v1_markers','filter site lengths ref ctrl1 ctrl2 ko1 ko2 ko3 ko4 ratio omit_min omit_max',out)
def mosaic(cache):
    genes='Atp6v1d Atp6v0d1 Atp6v1a Atp6v1b2 Atp6v1e1 Atp6v0c Atp6v1h Atp6v0a1'.split()
    perturb.selected=genes
    perturb.extra=['Atp6v1d_Syp','Atp6v1d_Atp6v1a','Atp6v1d_Atp6v0c','Atp6v1d_Atp6v0d1']
    def sink(k,head,rows):
        if k=='matched_effects':write('v1_cells',head,[r for r in rows if r[4] in genes+perturb.extra])
    perturb.write=sink
    perturb.main(cache)
def fly(d):
    genes=['Vha36-1','Vha36-2','Vha36-3']
    fr.genes=sorted(set(fr.genes+genes))
    fr.panels.update({'V1D':' '.join(genes)})
    def save(k,h,rows):
        if k=='fly_units.tsv':write('v1_heads',h,rows)
        else:assert list(tsv('../vesicle_reacidification/fly_inputs.tsv'))==[dict(zip(h.split(),r))for r in rows]
    fr.save=save
    a=fr.matrix(d)
    out=[]
    for mode,codes in [('KD','FGHI'),('gain','JKLM')]:
        cohorts=[[n for n in a if n.startswith(c)]for c in codes]
        assert list(map(len,cohorts))==[4,4,4,4 if mode=='KD' else 3]
        for g in genes+['V1D','V1','V0','Wwox','VGAT']:
            raw=[sum(a[u][g]for u in group)for group in cohorts]
            for ref in ['size','V1','sv']:
                full=[np.array([a[u][g]/a[u][ref] for u in group])for group in cohorts]
                if not all(min(z)>0 for z in full):
                    out.append([mode,g,ref,*raw,*[None]*5]);continue
                v=[np.log2(z)for z in full]
                def calc(groups):
                    y=[np.mean(t)for t in groups]
                    return y[0]-y[1],y[2]-y[3],y[2]-y[3]-y[0]+y[1]
                leave=[calc([np.delete(t,i)if b==j else t for b,t in enumerate(v)])[2]for j,w in enumerate(v) for i in range(len(w))]
                out.append([mode,g,ref,*raw,*[2**f for f in (*calc(v),min(leave),max(leave))]])
    write('v1_interaction','model feature ref LacZ_test LacZ_ref AB42_test AB42_ref LacZ_ratio AB42_ratio AB42_over_LacZ omit_min omit_max',out)
if __name__=='__main__':human();mosaic(Path(sys.argv[2]));fly(Path(sys.argv[1]))
