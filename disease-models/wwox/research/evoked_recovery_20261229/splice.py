"""Aggregate cell-model splice reads. The unit is a library.
For each deletion discard all reads overlapping that junction, even if they also overlap another.
"""
from models import tab,Path,sys,np,compare
from targets import genes
import csv
primary='SLC4A10 SLC4A8 ADORA1 SLC4A7 SLC16A7 SLC6A8 MPC1 CKB KCNQ2 KCNQ3 HCN1 HCN2 SLC12A5 SLC12A2 ATP1A3 SV2A WWOX'.split()
pairs=[t.split('/') for t in 'SLC4A10/SLC4A8 SLC4A10/SLC4A7 SLC4A10/SLC4A4 SLC16A7/MPC1 SLC6A8/SLC16A7 KCNQ2/HCN2 KCNQ2/KCNQ3 ADORA1/ADK SLC12A5/SLC12A2'.split()]
def rows(d,kind):
    return [dict((t[0],t[1:]) for t in csv.reader((d/f'SRR1245354{i}.{kind}.counts').open(),delimiter='\t')) for i in range(6)]
def fc(a):
    x=compare(np.array(a,dtype=float),[0,1],[2,3,4,5])
    return ['NA' if t is None else t for t in x]
def panel(d,o):
    qc=[];values=[];probes=[];ratios=[];drops=[]
    for method in ('accepted','cds','strict'):
        r=rows(d,method)
        sizes=np.array([int(t['TOTAL'][0]) for t in r])
        for i,t in enumerate(r):
            events=[list(map(int,t[s])) for s in t if ':' in s]
            assert all(0<=a<=n and 0<=b<=n for n,a,b in events)
            n,h,m=np.sum(events,axis=0)
            qc.append([f'SRR1245354{i}',method,*t['TOTAL'],n,h,m,m/n])
        sites=sorted(s for s in r[0] if ':' in s)
        assert all({s for s in t if ':' in s}==set(sites) for t in r)
        for col,quality in enumerate(['exact','Q20']):
            def vec(g):return np.array([int(t.get(g,[0,0])[col]) for t in r])
            pool={};by_gene={}
            for g in sorted(genes):
                selected=[s for s in sites if s.startswith(g+':')]
                if not selected:continue
                a=vec(g)
                m=a*1e6/sizes
                assert (a<=sum(vec(s) for s in selected)).all()
                assert all((a>=vec(s)).all() for s in selected)
                values.append([method,quality,g,len(selected),*a,*fc(m)])
                pool[g]=a
                by_gene[g]=selected
                if g not in primary:continue
                for s in selected:
                    t=vec(s)
                    probes.append([method,quality,s,*t,*fc(t*1e6/sizes)])
            for g,h in pairs+[(g,'SYN1+SNAP25+SYT1') for g in primary]:
                if not all(s in pool and np.min(pool[s])>0 for s in [g]+h.split('+')):continue
                left=pool[g]
                right=np.exp(np.log([pool[s] for s in h.split('+')]).mean(0))
                ratio=left/right
                ratios.append([method,quality,g,h,*ratio,*fc(ratio)])
                if '+' in h:continue
                for x in [g,h]:
                    for s in by_gene[x]:
                        residue=pool[x]-vec(s)
                        if np.min(residue)<=0:obs=['NA']*3
                        else:obs=fc(residue/right if x==g else left/residue)
                        drops.append([method,quality,g,h,s,*obs])
    common=' C1 C2 K1 K2 K3 K4 fold omit_lo omit_hi'
    tab(o/'library.tsv','run panel reads bases mixed events Q20 forward forward_proportion',qc)
    tab(o/'junction_genes.tsv','panel quality gene eligible'+common,values)
    tab(o/'junction_sites.tsv','panel quality site'+common,probes)
    tab(o/'junction_contrasts.tsv','panel quality numerator denominator'+common,ratios)
    tab(o/'junction_drop.tsv','panel quality numerator denominator removed fold omit_lo omit_hi',drops)
if __name__=='__main__':panel(*map(Path,sys.argv[1:]))
