"""Composition-agnostic gene reference check. Library permutations are coarse sensitivity only."""
import gzip,sys,re
from collections import Counter,defaultdict
from itertools import combinations
from common import *
root=Path(sys.argv[1])
ok={}; cds=Counter()
with gzip.open(root/'coordination/GC_220_ISOFORMS_20261217/source/r92.gtf.gz','rt') as f:
 for line in f:
    if ('\ttranscript\t' not in line and '\tCDS\t' not in line) or 'gene_name "' not in line:continue
    r=line.split('\t');a=dict(re.findall(r'(\w+) "([^"]+)"',r[-1]))
    t=a['transcript_id']+'.'+a['transcript_version']
    if r[2]=='CDS':cds[t]+=int(r[4])-int(r[3])+1
    elif a['transcript_biotype']=='protein_coding' and not any(k in line for k in ('cds_start_NF','cds_end_NF')):ok[t]=a['gene_name']
length=Counter()
for t,g in ok.items():length[g]=max(length[g],cds[t])
rows=[]
for acc,off,nc,nt in [('GSE158681','Syn_H',2,5),('GSE158682','Syn_C',4,7)]:
    path=next((root/'geo'/acc).glob('*TPM_Table.txt.gz'))
    with gzip.open(path,'rt') as f:
        it=csv.reader(f,delimiter='\t');names=next(it)[3:3+nt]
        assert all('Ctrl' in x for x in names[:nc])
        d=defaultdict(lambda:np.zeros(nt))
        for row in it:
            t=row[0]
            if t in ok and cds[t]>0:d[ok[t]]+=np.array(row[3:3+nt],float)
    labels=list(d)
    x=np.array([d[g] for g in labels])
    L=np.log2([length[g] for g in labels])
    results=defaultdict(list)
    for ids in combinations(range(nt),nc):
        ctrl=np.isin(np.arange(nt),ids)
        with np.errstate(divide='ignore',invalid='ignore'):
            v=np.log2(x)
            base=v[:,ctrl].mean(1)
            fc=v[:,~ctrl].mean(1)-base
        for g in 'Atp6v0c Atp6v0a1 Atp6v1a Slc32a1 Gad1 Gad2 Pgk1 Sdha Atp6v1b2'.split():
            i=labels.index(g)
            for k,wt in [(20,1),(50,1),(100,1),(50,0)]:
                dist=np.sqrt((base-base[i])**2+wt*(L-L[i])**2)
                dist[~np.isfinite(fc)]=np.inf
                dist[i]=np.inf
                ref=np.argsort(dist)[:k]
                assert np.all(np.isfinite(dist[ref]))
                results[g,k,wt].append((fc[i],np.median(fc[ref]),fc[i]-np.median(fc[ref]),(fc[ref]<=fc[i]).sum(),
                                         max(abs(base[ref]-base[i])),max(abs(L[ref]-L[i])),sum(dist[ref]<=1)))
    for (g,k,wt),values in results.items():
        raw,median,obs,r,d1,d2,t=values[0]
        rows.append([off,g,k,wt,2**raw,2**median,2**obs,r,d1,d2,t,sum(abs(v[2])>=abs(obs)-1e-10 for v in values),len(values)])
save('neighbors.tsv','region gene k length_weight fold neighbor_median relative count_lower max_log2_expression_gap max_log2_length_gap within_radius_one as_extreme allocations',rows)
