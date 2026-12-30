"""Probe removal and end bias. No fit to WWOX. Pressure-test ideal coverage."""
from identifiability import *
from math import log,exp

def run():
    inv={r['transcript']:r for r in tsv('tile_genes.tsv')}
    js={(r['transcript'],r['feature']):r for r in tsv('tile_junctions.tsv')}
    pressure=[];critical=[]
    for rec in tsv('linear_support.tsv'):
        if rec['design']!='edges' or rec['identifiable']!='1':continue
        g,n,keep=rec['gene'],rec['aa'],rec['annotation']
        ts=sorted(t for t,x in inv.items() if x['gene']==g and (keep=='all' or x['aa']!='NA'))
        keys,a=design(g,ts,inv,js,'edges')
        target=np.array([int(inv[t]['aa']==n) for t in ts])
        for i,k in enumerate(keys):
            sub=np.delete(a,i,axis=0)
            if any(target@z for z in nullspace(sub)):
                critical.append([g,n,keep,k])
        # Each column = one molecule type. Perturb expected edge densities with a
        # smooth three-prime bias, normalized to mean 1 along the whole cDNA.
        c=np.linalg.lstsq(a.T/71,target,rcond=None)[0]
        for ratio in [0.5,1,1.25,2]:
            for z,t in enumerate(ts):
                L=int(inv[t]['starts'])+85
                b=np.array([exp(log(ratio)*int(js[t,k]['split'])/L) if (t,k) in js else 0.0 for k in keys])
                if ratio!=1:b*=log(ratio)/(ratio-1)
                est=(a[:,z]*b)@c/71
                if ratio==1:assert abs(est-target[z])<1e-6
                est=round(est,10)
                pressure.append([g,n,keep,t,inv[t]['aa'],ratio,target[z],est,est-target[z]])
    write('essential_edges','gene aa annotation removed',critical)
    write('bias_pressure','gene aa annotation path path_aa end_ratio expected inferred error',pressure)
if __name__=='__main__':run()
