"""Exploratory background as fixed in longer_plan.md. Aggregate transcript TPM."""
from pathlib import Path
import math,sys,hashlib,gzip,csv,collections,re,itertools
import numpy as np
from ordinals import save
from choices import out
def models(d):
    cds=collections.defaultdict(list);exons=collections.defaultdict(list);groups=collections.defaultdict(set)
    with gzip.open(next(d.glob('Mus*gtf.gz')),'rt')as f:
        for l in f:
            if 'transcript_biotype "protein_coding"'not in l:continue
            r=l.strip().split('\t')
            if r[2]not in ('CDS','exon'):continue
            a=dict(re.findall(r'(\w+) "([^"]+)"',r[-1]))
            t=a['transcript_id']+'.'+a['transcript_version']
            groups[a['gene_id']].add(t)
            c=1 if r[6]=='+' else -1
            (cds if r[2]=='CDS'else exons)[t].append(tuple(sorted([int(r[3])*c,int(r[4])*c])))
    meta={}
    for t,s in cds.items():
        first=min(s)[0];end=max(s)[1]
        nt=sum(y-x+1 for x,y in s)
        tail=sum(max(0,y-max(end,x-1))for x,y in exons[t])
        if nt%3==0:meta[t]=(first,end,nt,tail)
    return groups,meta
def run(d):
    for line in (out.parent/'inhibitory_window_20261231'/'bulk.sha256').read_text().splitlines():
        h,f=line.split();assert hashlib.sha256((d/f).read_bytes()).hexdigest()==h
    groups,meta=models(d)
    amounts={};size={};measure={}
    for acc,tr in [('GSE158681',[('hip_S','S_Ctrl_','S_KO_'),('hip_N','N_Ctrl_','N_KO_'),('hip_global','WT_','KO_')]),('GSE158682',[('ctx_S','CRTX_S_Ctrl_','CRTX_S_KO_')])]:
        with gzip.open(next(d.glob(acc+'*gz')),'rt')as f:
            a=csv.reader(f,delimiter='\t')
            labels=next(a)[3:]
            keep=[r for r in a if r[0]in meta]
            T=[r[0]for r in keep];assert len(set(T))==len(T)
            size.update({r[0]:float(r[1]) for r in keep})
            data=np.array([r[3:]for r in keep],float)
            for name,ctrl,ko in tr:
                v,u=[data[:,[i for i,k in enumerate(labels)if k.startswith(s)]]for s in (ctrl,ko)]
                amounts[name]=dict(zip(T,zip(v.mean(1),u.mean(1),np.c_[v,u].mean(1))))
    A='ENSMUST00000025338.15';B='ENSMUST00000172792.7'
    allpairs=[]
    for gene,ids in groups.items():
        for i,j in itertools.permutations(sorted(ids&size.keys()),2):
            a,x,l,u=meta[i];b,y,m,v=meta[j]
            if size[i]>size[j]and a!=b and l>m:allpairs.append((gene,i,j,x==y,u-v))
    w,=[p for p in allpairs if p[1:3]==(A,B)]
    assert w[3]and w[4]>=500
    summary=[];picked=[];rep=[]
    def ratio(row,i,j):
        if i not in row or j not in row:return None
        a,b,_=row[i];c,d,_=row[j]
        if min(a,c,d)<=0:return None
        return float(b*c/(a*d))
    for name,row in amounts.items():
        target=ratio(row,A,B)
        for label,k in [('control',0),('pooled',2)]:
            def distance(i,j):
                return [math.log2(x/y)for x,y in [(size[i],size[A]),(size[j],size[B]),(row[i][k],row[A][k]),(row[j][k],row[B][k])]]
            cand=[]
            for g,i,j,same,delta in allpairs:
                if g==w[0]:continue
                q=ratio(row,i,j)
                if q is None or min(row[i][k],row[j][k])<=0:continue
                x=distance(i,j)
                cand.append((math.sqrt(sum(t*t for t in x)),g,i,j,q,same,delta,max(map(abs,x))))
            cand.sort()
            for pool,f in [('shared',lambda p:p[5]),('all',lambda p:True),('tail',lambda p:p[5]and p[6]>=500)]:
                used=set();ret=[]
                for p in cand:
                    if f(p)and p[1]not in used:used.add(p[1]);ret.append(p)
                for rank,p in enumerate(ret[:100],1):picked.append([name,label,pool,rank,*p])
                for n,subset in [('25',ret[:25]),('100',ret[:100]),('box',[p for p in ret if p[7]<=1])]:
                    h=[p[4]for p in subset]
                    summary.append([name,label,pool,n,len(ret),len(h),subset[-1][0]if h else 'NA',target,np.median(h)if h else 'NA',sum(z<=target for z in h),sum(z<1 for z in h)])
                    if name=='hip_S':
                        for p in subset:
                            folds=[ratio(d,p[2],p[3])for d in amounts.values()]
                            if None not in folds:rep.append([label,pool,n,*p[1:4],*folds,int(all(z<1 for z in folds)),int(all(z<=ratio(d,A,B)for z,d in zip(folds,amounts.values())))])
    save('longer_summary.tsv','model fit pool subset eligible selected max_distance target median as_low lower',summary)
    save('longer_controls.tsv','model fit pool rank distance gene numerator denominator fold same_stop extra_tail bound',picked)
    save('longer_transfer.tsv','fit pool subset gene numerator denominator '+' '.join(amounts)+' all_lower all_as_low',rep)
if __name__=='__main__':run(Path(sys.argv[1]))
