"""Contrast coding identity with independent junction references.
python3 gad220.py IG1_CACHE DEVELOPMENT_CACHE RIBOTAG_CACHE OUT
"""
from dpanel193 import *
from itertools import combinations
def save(out,k,header,rows):
    write_table(out/(k+Path(__file__).stem[-3:]+'.tsv'),header,[[('NA' if not np.isfinite(t) else round(float(t),7)) if isinstance(t,(float,np.floating)) else t for t in r]for r in rows])
gs=['Gad2','Gad1','Slc6a1','Slc32a1','Gabrd','Gabrg2','Pvalb','Kcnc1','Wwox','Syt1','Syt2','Ckb','Ckmt1','Slc6a11']
pairs=[('Gad2','Gad1'),('Slc6a1','Slc32a1'),('Gabrd','Gabrg2'),('Syt2','Syt1'),('Ckb','Ckmt1')]
def annotated(cache,genes):
    tx=defaultdict(list);cds=defaultdict(int);names={}
    pat=re.compile('gene_name "('+'|'.join(genes)+')"')
    with gzip.open(cache/'gtf.gz','rt')as f:
        for l in f:
            if not ('\texon\t' in l or '\tCDS\t' in l):continue
            if 'transcript_biotype "protein_coding"' not in l:continue
            m=pat.search(l)
            if not m:continue
            g=m[1];t=l.split('transcript_id "')[1].split('"')[0]
            c,_,kind,a,b,_,s,*more=l.split('\t',7)
            names[t]=g
            if kind=='exon':tx[t].append(('chr'+c,s,int(a),int(b)))
            else:cds[t]+=int(b)-int(a)+1
    assert set(genes)==set(names.values())
    def edges(t):
        a=sorted(tx[t])
        return {(c,s,v+1,x-1)for (c,s,u,v),(_,_,x,y) in zip(a,a[1:])}
    selected={};shared={}
    for g in genes:
        tt=[t for t,z in names.items()if z==g]
        limit=1500 if g in ['Gad1','Gad2']else .9*max(cds[t]for t in tt)
        selected[g]=[t for t in tt if cds[t]>=limit]
        shared[g]=sorted(set.intersection(*(edges(t)for t in selected[g])))
    return names,cds,selected,shared
def relative(x,y,c):
    if min(x)<=0 or min(y)<=0:return np.nan
    w=np.log2(x/y);return 2**(w[~c].mean()-w[c].mean())
def bulk(cache,out,names,cds,selected,shared):
    qc=[];a=[]
    for region,num in [('CTX',2),('HPC',1)]:
        path,=list(cache.glob('GSE15868'+str(num)+'*TPM*gz'))
        with gzip.open(path,'rt')as f:
            rd=csv.reader(f,delimiter='\t')
            labels=next(rd)[3:]
            keep=np.array(['S_Ctrl_'in n or 'S_KO_'in n for n in labels])
            ctrl=np.array(['S_Ctrl_'in n for n in labels])[keep]
            assert ctrl.sum()==(4 if num==2 else 2) and sum(keep)==(7 if num==2 else 5)
            tp={};eff={}
            for line in rd:
                t=line[0].split('.')[0]
                if t in names:
                    tp[t]=np.array(line[3:],float)[keep];eff[t]=float(line[2])
        for t,g in names.items():
            qc.append([region,g,t,cds[t],int(t in selected[g]),len(shared[g]),eff[t],tp[t][ctrl].mean(),tp[t][~ctrl].mean()])
        for mode,layer in product(('all_coding','long'),('TPM','mass_proxy')):
            v={g:sum(tp[t]*(eff[t] if layer=='mass_proxy'else 1)for t,h in names.items()if g==h and(mode=='all_coding'or t in selected[g])) for g in gs}
            for h,j in pairs:
                drops=[]
                for l in range(len(ctrl)):
                    z=np.arange(len(ctrl))!=l;drops.append(relative(v[h][z],v[j][z],ctrl[z]))
                a.append([region,h+'/'+j,mode,layer,relative(v[h],v[j],ctrl),min(drops),max(drops)])
    save(out,'coding','region gene transcript CDS_nt keep shared_introns effective_length control_TPM loss_TPM',qc)
    save(out,'ratio','region pair mode layer fold low high',a)
def scan(path,vis,shared,table,ratios):
    needed=set(sum(shared.values(),[]))
    labels,values,match=counts(path,needed,vis)
    group='light' if vis else 'age'
    agg={}
    for gene,js in shared.items():
        if not js:continue
        for intr in js:
            for (g,t,s),v in zip(labels,values[intr]):table.append([group,g,t,s,gene,*intr,int(intr in match),v])
        agg[gene]=np.stack([values[intr]for intr in js])
    for h,j in pairs:
        if h not in agg or j not in agg:continue
        for a,b in (list(product(order,[*clock,'all']))if vis else [(a,'a+b')for a in ages]):
            mask=[i for i,(l,k,n) in enumerate(labels) if l==a and(b=='all'or not vis or b==k)]
            x,y=[agg[g][:,mask]for g in [h,j]]
            q,r=x.sum(1),y.sum(1)
            u,v=np.mean(x,0),np.mean(y,0)
            s=[uu/vv for uu,vv in zip(u,v)if vv>0]
            t=[a1/b1 for a1,b1 in product(q,r)if b1>0]
            ratios.append([group,a,b,len(mask),h+'/'+j,len(q),len(r),sum(q),sum(r),q.mean()/r.mean()if r.sum()else np.nan,np.median(q)/np.median(r)if np.median(r)else np.nan,len(s),min(s,default=np.nan),max(s,default=np.nan),min(t,default=np.nan),max(t,default=np.nan)])
if __name__=='__main__':
    cache,dev,v,out=map(Path,sys.argv[1:])
    for d,k in [(cache,'ig1'),(dev,'dev193'),(v,'visual182')]:check(d,k+'.sha256')
    args=annotated(cache,gs)
    bulk(cache,out,*args)
    t=[];r=[]
    for folder,vis in [(dev,False),(v,True)]:scan(folder,vis,args[-1],t,r)
    save(out,'junction','study age_class rep_light library gene chr strand start end mapped reads',t)
    save(out,'reference','study age_class rep_light n pair edge1 edge2 reads1 reads2 mean_ratio median_ratio n_ratio min_sample max_sample min_edge max_edge',r)
