"""Assess Pcca vs Pccb across annotations, regions and reference cohorts.
python3 subunit204.py IG1_CACHE OUTPUT
"""
from general194 import *
def save(out,k,header,rows):
    write_table(out/(k+Path(__file__).stem[-3:]+'.tsv'),header,[[('NA' if not np.isfinite(t) else round(float(t),7)) if isinstance(t,(float,np.floating)) else t for t in r]for r in rows])
panel="Pcca Pccb Mcee Mut Oxct1 Acat1 Bdh1 Btd Hlcs Slc5a6 Pc Mccc1 Mccc2 Acaca Acacb Suclg1 Sucla2 Suclg2".split()
def load_ex(ig):
    check(ig,'ig1.sha256')
    span={};info={};coding=defaultdict(int)
    with gzip.open(ig/'gtf.gz','rt')as f:
        for l in f:
            if l.startswith('#')or'gene_name "'not in l:continue
            r=l.strip().split('\t')
            if r[2]not in ('transcript','gene','CDS'):continue
            g=l.split('gene_name "')[1].split('"')[0]
            if r[2]=='gene':
                if g in span:span[g]=None
                else:span[g]=(r[0],int(r[3]),int(r[4]),l.split('gene_id "')[1].split('"')[0])
                continue
            t=l.split('transcript_id "')[1].split('"')[0]
            if r[2]=='CDS':
                coding[t]+=int(r[4])-int(r[3])+1
                continue
            typ=l.split('transcript_biotype "')[1].split('"')[0]
            info[t]=(g,typ,typ=='protein_coding'and'cds_start_NF'not in l and'cds_end_NF'not in l)
    for num in (1,2):
        with gzip.open(next(ig.glob('GSE15868'+str(num)+'*TPM*gz')),'rt')as f:
            it=csv.reader(f,delimiter='\t')
            ids=next(it)[3:]
            obs={r[0].split('.')[0]:(float(r[1]),float(r[2]),np.array(r[3:],float))for r in it if r[0].split('.')[0]in info}
        yield num,span,info,coding,ids,obs
def run(ig,out):
    assert digest(out/'plan204.md')=='280d327ff773eaad8751d1e53973a7fd68426517215c20e17fa7d84a45bda7e1'
    iso=[];rat=[];peers=[];part=[];main=[]
    for num,span,info,coding,ids,obs in load_ex(ig):
        for t,(ln,eff,val)in obs.items():
            g,typ,full=info[t]
            if g in panel:
                for s,v in zip(ids,val):iso.append([num,g,*span[g],t,typ,int(full),coding[t],ln,eff,s,v])
        for scope in ('all','coding','complete'):
            gtx=defaultdict(list)
            for t in obs:
                g,typ,full=info[t]
                if not span.get(g):continue
                if scope!='all'and typ!='protein_coding':continue
                if scope=='complete'and not full:continue
                gtx[g].append(t)
            raw={g:sum(obs[t][2]for t in ts)for g,ts in gtx.items()}
            for model,(s,a,b)in models.items():
                if s!=num:continue
                sel=a+b
                n=len(sel);w=diffmat(n,len(a))
                gs=sorted(g for g in raw if min(raw[g][sel])>0)
                data=np.log2(np.stack([raw[g][sel]for g in gs]))
                base=data.mean(1)
                spans=np.log2([span[g][2]-span[g][1]+1 for g in gs])
                contrast=data@w.T
                median=np.median(contrast,axis=0)
                for g in panel:
                    if g in gs:
                        k=gs.index(g)
                        part.append([model,scope,g,len(gtx[g]),int(round(2**spans[k])),2**base[k],2**contrast[k,0],2**(contrast[k,0]-median[0])])
                for left,right in [('Pcca','Pccb'),('Mccc1','Mccc2'),('Pcca','Mccc1'),('Pccb','Mccc2')]:
                    if not {left,right}<=set(gs):
                        print(model,scope,'missing',left,right);continue
                    i,j=map(gs.index,(left,right))
                    def score(v):
                        drop=2**v[1:n+1]
                        return [2**v[0],min(drop),max(drop),sum(abs(v[n+1:])>=abs(v[0])-1e-10),len(v)-n-1]
                    for mode in ('TPM','effective_weight'):
                        def gene(g,omit=''):
                            return sum(obs[t][2][sel]*(obs[t][1]if mode!='TPM'else 1)for t in gtx[g]if t!=omit)
                        for omit in ['']+gtx[left]+gtx[right]:
                            x,y=gene(left,omit),gene(right,omit)
                            if np.any(x<=0)or np.any(y<=0):continue
                            f=w@np.log2(x/y)
                            rat.append([model,scope,left,right,mode,omit or 'none',*score(f)])
                    if left!='Pcca'or right!='Pccb':continue
                    for typ in ['level','level_span']:
                        pri=np.array([g not in panel for g in gs])
                        ix=[]
                        for k in (i,j):
                            d=np.sqrt((base-base[k])**2+(typ=='level_span')*(spans-spans[k])**2)
                            loc=np.argsort(np.where(pri,d,np.inf),kind='stable')[:100]
                            ix.append(loc)
                            for rank,q in enumerate(loc,1):
                                peers.append([model,scope,typ,gs[k],rank,gs[q],d[q],round(2**spans[q]),2**base[q],2**contrast[q,0]])
                        for h in (25,50,100):
                            l,r=[np.median(contrast[idx[:h]],axis=0)for idx in ix]
                            x,y=contrast[i]-l,contrast[j]-r
                            allpairs=contrast[ix[0][:h],0,None]-contrast[ix[1][:h],0][None,:]
                            main.append([model,scope,typ,h,2**l[0],2**r[0],2**x[0],2**y[0],*score(x-y),np.mean(allpairs<=(contrast[i,0]-contrast[j,0]))])
    save(out,'tx','family gene chr start end stable transcript type complete CDS length effective library TPM',iso)
    save(out,'ratios','key scope numerator denominator unit omitted fold low high extreme assignments',rat)
    save(out,'sets','key scope mode gene rank peer distance span level fold',peers)
    save(out,'biotin','key scope gene nt span pooled fold relative',part)
    save(out,'residual','key scope mode n Pcca_ref Pccb_ref relative_a relative_b contrast drop_min drop_max extreme assignments ordered_peer_tail',main)
if __name__=='__main__':run(Path(sys.argv[1]),Path(sys.argv[2]))
