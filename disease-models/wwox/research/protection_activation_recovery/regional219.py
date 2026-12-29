"""Regional support check and study contrast. From repo root:
python3 regional219.py PUBLIC_CACHE OUT
"""
from transport218 import *
from random207 import balance,permute
from gated217 import rho
def save(out,k,header,rows):
    write_table(out/(k+Path(__file__).stem[-3:]+'.tsv'),header,[[('NA' if not np.isfinite(t) else round(float(t),7)) if isinstance(t,(float,np.floating)) else t for t in r]for r in rows])
def sample(cache,out):
    old=ix.statecell.inputs
    def inputs(path):
        old(path)
        ix.check(path,'gat218.sha256')
        names={z.upper():z for z in 'Slc6a1 Slc6a11 Slc32a1 Gad1 Gad2 Gabrd Gabrg2 Gabrb3 Wwox Syt1 Syn1 Snap25 Kcnc1 Pvalb'.split()}
        return [names[k] for k in targets]
    try:
        ix.statecell.inputs=inputs
        _,_,a,d,x,src,lit,cat,ctx,hip,exc,inh,pv,th,nn=ix.statecell.load_arms(cache)
    finally:ix.statecell.inputs=old

    ix.genes=targets
    ix.pairs=['GAD2/GAD1','SLC6A1/SLC32A1']
    exp=targets+ix.pairs
    summary=[];tally=[];null=[]
    rng=np.random.default_rng(20261229219)
    for k,bins in product((1,2),(1,5,10)):
        matched=[ix.match(a,d,cat,use&inh,k,bins)for use in [hip,ctx]]
        for mode,spare in product(('all','sourcebatch','sourcebatchclass'),(False,True)):
            if mode=='all':
                by=[[(p,q,min(len(p),len(q)))for p,q in grp if not spare or len(q)>len(p)]for grp in matched]
            else:
                matchkey=cat.copy()
                if mode=='sourcebatchclass':
                    matchkey[:,1]=np.unique(cat[:,[1,3]],axis=0,return_inverse=True)[1].ravel()
                by=balance(matched,matchkey,'overlap',spare)
            tmp=[];sim=[]
            for region,rows in zip(['hip','ctx'],by):
                meta=[k,bins,mode,int(spare),region]
                s=set(src[p[0]]for p,q,w in rows);litters=sorted(set(lit[p[0]]for p,q,w in rows))
                tally.append(meta+[len(s),len(litters),sum(w for p,q,w in rows),sum(len(p)for p,q,w in rows)])
                if len(litters)<2:continue
                v,p,loo,raw,wt,l,n=ix.summarize(rows,x,d,lit)
                tmp.append((v,p,loo))
                if spare and bins==5:
                    xp=x[:,[targets.index('GAD2'),targets.index('GAD1'),targets.index('SLC6A1')]]*1e6/d[:,None]
                    xp=np.column_stack([xp,np.ones(len(xp))])
                    block=np.column_stack([permute(rows,xp[:,[0,1]],rng,5000,True)[:,0],permute(rows,xp[:,[2,3]],rng,5000,True)[:,0]])
                    assert np.allclose(block[0],v[[exp.index('GAD2/GAD1'),exp.index('SLC6A1')]],equal_nan=True)
                    sim.append(block)
                for gene in ['SLC6A1','GAD2','GAD1','GAD2/GAD1','SLC6A1/SLC32A1','GABRD']:
                    i=exp.index(gene);y=loo[:,i];ys=y[np.isfinite(y)]
                    summary.append(meta+[gene,raw[0][i],raw[1][i],v[i],p[i],len(ys),min(ys,default=np.nan),max(ys,default=np.nan)])
            if len(tmp)==2 and mode!='all':
                f,r,t=[ix.div(u,v)for u,v in zip(*tmp)]
                for gene in ['SLC6A1','GAD2/GAD1','GAD2','GAD1','SLC6A1/SLC32A1']:
                    i=exp.index(gene);y=t[:,i];ys=y[np.isfinite(y)]
                    summary.append([k,bins,mode,int(spare),'hip_vs_ctx',gene,'NA','NA',f[i],r[i],len(ys),min(ys,default=np.nan),max(ys,default=np.nan)])
                if len(sim)==2:sim.append(ix.div(*sim))
            for region,draw in zip(['hip','ctx','hip_vs_ctx'],sim):
                for gene,val in zip(['GAD2/GAD1','SLC6A1'],draw.T):
                    v=val[1:];v=v[(v>0)&np.isfinite(v)]
                    if not len(v)or val[0]<=0:continue
                    null.append([k,bins,mode,region,gene,val[0],len(v),*np.quantile(v,[.025,.5,.975]),sum(v<=val[0]),sum(abs(np.log(v))>=abs(np.log(val[0])))])
    save(out,'support','control bins scope spare region mice litters weight wwox_cells',tally)
    save(out,'regional','control bins scope spare region feature wwox_umi ref_umi fold pooled drops low high',summary)
    save(out,'sham','control bins scope region feature fold draws p025 p500 p975 lower either',null)
def bulk(out):
    tag=[];ear=[]
    cols,m=counts();tags,cb=tagsets(cols)
    for t in (tags,cb):
        use=design(cols,t,REGIONS if len(t)==7 else REGIONS[:3])
        mutant=labels(['CTX_'+s for s in t])[0]
        def f(a,b):
            q=np.log2(m[a][use]/m[b][use]);front=q[:3].mean(0)
            return ([*q,front,q[-1]-front] if len(t)==7 else [*q,front])
        for r,v,y in zip([*REGIONS,'front','CB_vs_front']if len(t)==7 else [*REGIONS[:3],'front'],f('GAD2','GAD1'),f('SLC6A1','SLC32A1')):
            tag.append([len(t),r,*test(v,t),rho(v,y),rho(v[mutant],y[mutant]),rho(v[~mutant],y[~mutant])])
    for name,method,x,c,total in readtissue(['GAD1','GAD2']):
        v=np.log2(x['GAD2']/x['GAD1'])
        dif=lambda z:2**(v[z&~c].mean()-v[z&c].mean())
        om=[dif(j!=np.arange(len(v)))for j in range(len(v))]
        ear.append([name,method,dif(c|~c),min(om),max(om)])
    save(out,'tissue','model method gad2_gad1 low high',ear)
    save(out,'tags','tag_count region fold min_drop max_drop male female sexfold extreme assignments all_rho mut_rho wt_rho',tag)
if __name__=='__main__':
    cache,out=map(Path,sys.argv[1:])
    bulk(out);sample(cache,out)
