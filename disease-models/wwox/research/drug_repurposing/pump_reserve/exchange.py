"""Exploratory test for a regulator exchange. Nuclear traces cannot establish surface occupancy."""
import sys,gzip
from extract import parse,flags,line
from cross import gates,panel,Path,csv,P,np
out=[]
for k in ('ctrl','ko'):
    def path(t):return gzip.open(Path(sys.argv[1])/'geo/GSE158684'/('GSE158684_'+k+'_filtered_'+t+'.gz'))
    d,z,l=parse(path('features.tsv'),path('matrix.mtx'))
    x=np.stack([z[:,l[g]] for g in panel],axis=1)
    net=d-z[:,l['Ttr']]
    astro=gates(x)
    ntag=sum((z[:,l[g]]>0).astype(int) for flag in flags[:2] for g in flag.split())
    no=(z[:,l['Atp1a3']]==0)&(ntag==0)
    astro['no_neural']=astro['base']&no
    astro['strict_clean']=astro['strict']&no&(z[:,l['Ttr']]==0)
    astro['strict_nonalphathree']=astro['strict']&no
    astro['deep']=astro['base']&(net>=3000)
    astro['gliatrace']=astro['base']&(z[:,l['Ttr']]>0)
    astro['noTtr']=astro['base']&(z[:,l['Ttr']]==0)
    astro['neuronal']= (ntag>=2)&(sum((z[:,l[g]]>0).astype(int) for g in line)<=1)
    for name,m in astro.items():
        use=m&(net>=500)
        g1,g6,p1,p2,pa=[z[use,l[g]] for g in ['Fxyd1','Fxyd6','Atp1a1','Atp1a2','Atp1a3']]
        for g,v in [('Fxyd1',g1),('Fxyd6',g6)]:
            out.append([k,name,g,sum(use),sum(net[use]),sum(v),sum(v>0),sum(v>1),round(sum(v)/sum(net[use])*1e6,3),*[sum((v>0)&(p>0)) for p in (p1,p2,pa)],sum((g1>0)&(g6>0))])
with (P/'exchange.tsv').open('w') as stream:
    w=csv.writer(stream,delimiter='\t',lineterminator='\n')
    w.writerow('group definition gene n total_net umi positive multi cpm with_a1 with_a2 with_a3 with_both_regulators'.split())
    w.writerows(out)
