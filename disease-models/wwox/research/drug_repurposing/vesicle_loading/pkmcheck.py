"""Leverage of short annotated Pkm sequences. No inference of actual reads or splice count."""
from common import *
import sys,gzip
from collections import defaultdict
files=Path(sys.argv[1])
meta=list(csv.DictReader(open('pkm_annotation.tsv'),delimiter='\t'))
labels={r['transcript']:r['label'] for r in meta}
seq=defaultdict(str)
with gzip.open(files/'reference_ensembl_r92/Mus_musculus.GRCm38.cdna.all.fa.gz','rt') as st:
    for s in st:
        if s.startswith('>'):t=labels.get(s[1:].split()[0])
        elif t:seq[t]+=s.strip()
windows=[]
for k,f in [(50,50),(75,75),(100,100),(150,150),(50,200),(75,250),(100,300),(150,350)]:
    make=lambda s:[(s[i:i+k],s[i+f-k:i+f]) for i in range(len(s)-f+1)]
    codes={t:make(s) for t,s in seq.items()}
    for t in sorted(codes):
        own=codes[t];v=[set(codes[a]) for a in ('Pkm-201','Pkm-202')]
        others=set.union(*(set(codes[a]) for a in codes if a!=t))
        windows.append([k,f,t,len(own),sum(i in v[0] for i in own),sum(i in v[1] for i in own),sum(i in v[0] or i in v[1] for i in own),sum(i not in others for i in own)])
save('pkm_overlap.tsv','read fragment label possible same_M2 same_M1 same_either unique',windows)
rows=[]
for acc,arms in [('GSE158681',[('Syn_H','S_Ctrl_','S_KO_'),('Nestin_H','N_Ctrl_','N_KO_'),('global_H','WT_','KO_')]),('GSE158682',[('Syn_C','CRTX_S_Ctrl_','CRTX_S_KO_')])]:
    path,=(files/'geo'/acc).glob('*TPM_Table.txt.gz')
    with gzip.open(path,'rt') as st:
        lines=csv.reader(st,delimiter='\t')
        names=next(lines)[3:]
        r={labels[a[0]]:np.array(a[1:],float) for a in lines if a[0] in labels}
    for reg,c,g in arms:
        for main in ('all','except208','complete','208'):
            terms={'all':list(r),'except208':[k for k in r if k!='Pkm-208'],'complete':['Pkm-201','Pkm-202'],'208':['Pkm-208']}[main]
            for label,k in [('TPM',None),('length',0),('effective',1)]:
                y=sum(r[t][2:]*(1 if k is None else r[t][k]) for t in terms)
                a,b=[y[[n.startswith(h) for n in names]] for h in (c,g)]
                ratio=lambda x,z:z.mean()/x.mean() if x.mean()>0 else np.nan
                loo=[ratio(np.delete(a,i),b) for i in range(len(a))]+[ratio(a,np.delete(b,i)) for i in range(len(b))]
                lo=np.nanmin(loo) if np.isfinite(loo).any() else np.nan
                hi=np.nanmax(loo) if np.isfinite(loo).any() else np.nan
                rows.append([reg,main,label,a.mean(),b.mean(),ratio(a,b),lo,hi,sum(~np.isfinite(loo))])
save('pkm_length.tsv','region set weight ctrl loss ratio min_omit max_omit undefined_omissions',rows)
