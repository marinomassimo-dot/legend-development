"""Public aggregate RNA sensitivity, no regional renaming or inference of linked animals."""
from capture import *
import re
from itertools import combinations
panels=dict(neural='SYN1 SNAP25 SYT1 RBFOX3',glut='SLC17A7 CAMK2A GRIA1 GRIN1',astro='ALDH1L1 AQP4 SOX9 HEPACAM',inh='GAD1 GAD2 SLC32A1',pre='SYN1 SNAP25 SYT1')
queries='ADORA1 ADORA2A ADORA2B ADORA3 NT5E ADK ADA SLC29A1 SLC29A2 ENTPD1 PANX1 GRIN2B GRIN1 GJA1 SLC6A11 SLC6A1 GABBR1 GABBR2 WWOX'.split()
def matrices(folder,p47):
    for line in (root/'inhibitory_window_20261231'/'bulk.sha256').read_text().splitlines():
        h,f=line.split();assert hashlib.sha256((folder/f).read_bytes()).hexdigest()==h
    mapping={};coding={}
    with gzip.open(next(folder.glob('Mus*cdna*.gz')),'rt')as f:
        for l in f:
            if l.startswith('>'):
                m=re.search(r'gene_symbol:(\S+)',l)
                if m:
                    t=l[1:].split()[0];mapping[t]=m[1].upper()
                    if 'transcript_biotype:protein_coding 'in l:coding[t]=mapping[t]
    for acc,groups in [('GSE158681',[('hip_S','S_Ctrl_','S_KO_'),('hip_N','N_Ctrl_','N_KO_'),('hip_global','WT_','KO_')]),('GSE158682',[('ctx_S','CRTX_S_Ctrl_','CRTX_S_KO_')]),('GSE156243',[('org','cwt','cko')]),('GSE215425',[(r+'_P47T',r+'_WT/',r+'_P47T/')for r in ['HPC','CTX','PFC','CB']])]:
        path=next(folder.glob(acc+'*gz')) if acc!='GSE215425' else p47
        if acc=='GSE215425':assert hashlib.sha256(path.read_bytes()).hexdigest()=='d654f6bdd2a4ac5b3e24741f16962503a711575c72aa92a2c729a7a0cf04c18c'
        j=1 if acc=='GSE156243'else 2 if acc=='GSE215425'else 3
        with gzip.open(path,'rt')as f:
            r=csv.reader(f,delimiter='\t')
            names=next(r)[j:];values=[];ids=[]
            for row in r:values.append([float(x)for x in row[j:]]);ids.append(row[int(j==2)].upper() if j!=3 else row[0])
        x=np.array(values);counts=Counter(ids)
        for tag,labels in ([('all',mapping),('coding',coding)] if j==3 else [('gene',None)]):
            arr={}
            for i,k in enumerate(ids):
                gene=labels.get(k)if labels is not None else (k if counts[k]==1 else None)
                if not gene:continue
                if gene not in arr:arr[gene]=x[i].copy()
                else:arr[gene]+=x[i]
            for name,c,k in groups:
                a,b=[[i for i,v in enumerate(names)if v.startswith(key)]for key in [c,k]]
                assert min(len(a),len(b))>=2
                n=a+b
                yield acc,name,tag,[names[i]for i in n],np.arange(len(n))>=len(a),x[:,n].sum(0),{u:t[n]for u,t in arr.items()}
def study(folder,p47,out):
    info=[];data=[];rows=[]
    for acc,name,tag,samples,g,total,a in matrices(folder,p47):
        pos=np.array([v for v in a.values()if v.min()>0])
        L=np.log2(pos)
        med=np.median(L-L.mean(1,keepdims=True),axis=0)
        ref={'library':np.log2(total),'center':med}
        for u,w in panels.items():
            if all(t in a and min(a[t])>0 for t in w.split()):ref[u]=np.mean([np.log2(a[t]) for t in w.split()],axis=0)
        meta=dict(study=acc,model=name,method=tag)
        for i,k in enumerate(samples):
            data.append(dict(**meta,index=i+1,label=k,variant=int(g[i]),total=total[i],center_log=med[i],**{t:a[t][i]if t in a else 'NA'for t in queries}))
        for t in queries:
            if t not in a:continue
            y=a[t];info.append(dict(**meta,gene=t,ctrl=(~g).sum(),ko=g.sum(),ctrl_min=min(y[~g]),ko_min=min(y[g]),ctrl_mean=y[~g].mean(),ko_mean=y[g].mean(),positive_features=len(L)))
            if min(y)<=0:continue
            for key,base in ref.items():
                z=np.log2(y)-base
                def fold(mask):return 2**(z[g&mask].mean()-z[(~g)&mask].mean())
                omission=[fold(np.arange(len(z))!=i)for i in range(len(z))]
                comp=2**(z[g,None]-z[None,~g])
                rows.append(dict(**meta,gene=t,ref=key,fold=fold(np.ones(len(y),bool)),low=min(omission),high=max(omission),pairs=comp.size,pairs_lower=int((comp<1).sum())))
    for tag,a in [('fold',rows),('levels',info),('values',data)]:
        dump(out/('across_'+tag+'.tsv'),[serial(r)for r in a])
if __name__=='__main__':study(*map(Path,sys.argv[1:]))
