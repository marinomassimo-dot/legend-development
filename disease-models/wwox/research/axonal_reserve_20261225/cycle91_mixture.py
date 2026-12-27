"""One fixed two-component sensitivity. All fractions refer to recovered RNA, not cell number."""
import csv,sys
from pathlib import Path
out=Path(sys.argv[1])
with (out/'cycle91_organoids.tsv').open() as f:
    data={(r['sample'],r['gene'],r['cluster']):r for r in csv.DictReader(f,delimiter='\t')}
with (out/'cycle91_mixture.tsv').open('w') as f:
    w=csv.writer(f,delimiter='\t',lineterminator='\n')
    w.writerow('sample gene ref_RNA_share within_per_million rest_per_million observed_KO_WT required_share feasible implied_at_P2RX7_share'.split())
    for s in sorted(set(k[0] for k in data)):
        for gene,target in [('P2RX7',2.27494),('PANX1',.799864),('ABCC1',1.620362),('SLC7A11',.631977),('GSR',1.189849),('GPX1',.669195)]:
            def counts(c):
                x=data[s,gene,c]
                return int(x['depth']),int(x['UMIs'])
            d,n=counts('all')
            a,k=counts('Astrocytes')
            x,y,z=1e6*k/a,1e6*(n-k)/(d-a),1e6*n/d
            if x==y or z==0:continue
            u=(target*z-y)/(x-y)
            if gene=='P2RX7':p=u
            w.writerow([s,gene,round(a/d,5),round(x,4),round(y,4),target,round(u,5),int(0<=u<=1),round((p*x+(1-p)*y)/z,5)])
