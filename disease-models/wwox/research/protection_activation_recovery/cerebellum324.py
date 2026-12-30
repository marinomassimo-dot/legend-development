"""Public aggregate only. Run cerebellum324.py CACHE OUT with 315 cerebellar reference and 323 inputs."""
from receptor308 import HERE,csv,np,sys,dump,counts,REGIONS,baseline,coverage
from branch276 import design,fold,pinned
from itertools import product,combinations
import cells315 as cb
from pathlib import Path
genes=['KCNC1','KCNC2','KCNC3','KCNC4','SYT2','PVALB']
panels={'inhibitory':['GAD1','GAD2','SLC32A1'],'purkinje':['PCP2','GRID2'],'granule':['CBLN1','GABRA6','GRM4'],
        'neuronal':['SYN1','SNAP25','SYT1','MAP2']}
def foldcheck(s,tag,ref,x,c):
    v=ref[s,tag]
    baseline('KCNC1 over KCNC2',x,float(v['ratio']),axes=[('control',c.sum()),('loss',(~c).sum())],
             reference_axes=[('control',int(v['control'])),('loss',int(v['loss']))],
             settings=(s,tag),reference_settings=(v['study'],v['region_or_method']),atol=1.1e-6)
def check(path):
    ref={(v['study'],v['region_or_method']):v for v in csv.DictReader(open(HERE/'tissue323.tsv'),delimiter='\t') if
         v['numerator']=='KCNC1'and v['denominator']=='KCNC2'and v['study']in ['GSE215425','GSE158681','GSE158682']}
    done=[];seq,t=counts();a=[];b=[];e=[]
    for r in REGIONS:
        take=np.array([i.startswith(r+'_')for i in seq])
        ids=np.array(seq)[take]
        c=np.array(['P47T/P47T'not in s for s in ids])
        m=np.array(['_M'in s for s in ids])
        pool=np.array(list(t.values()))[:,take]
        ok=np.all(pool>0,1);z=np.log(pool[ok])
        cent=np.median(z-z.mean(1,keepdims=True),0)
        raw={g:t[g][take]for g in genes+sum(panels.values(),[])}
        assert min(min(x)for x in raw.values())>0,r
        log={g:np.log(v)for g,v in raw.items()}
        log.update({k:np.mean([log[j]for j in p],0)for k,p in panels.items()})
        log['median']=cent;log['total_unique']=np.log(pool.sum(0))
        def groups(keep,c):return [keep&c&~m,keep&~c&~m,keep&c&m,keep&~c&m]
        allg=groups(np.ones(len(c),bool),c)
        temp=[list(combinations(np.where(m==i)[0],sum((m==i)&c))) for i in [False,True]]
        perms=[np.isin(np.arange(len(c)),u+v)for u,v in product(*temp)]
        for g in genes+list(panels):
            for d in ['median','total_unique','KCNC2','SYT2',*panels]:
                if d==g:continue
                y=log[g]-log[d]
                def f(group):return np.exp(np.mean([y[h].mean()*j for h,j in zip(group,[-2,2,-2,2])]))
                q=f(allg)
                vals=[f(groups(np.ones(len(c),bool),ci))for ci in perms]
                jack=[f(k)for k in (groups(h,c)for h in ~np.eye(len(c),dtype=bool))if all(j.any() for j in k)]
                a.append([r,g,d,*[sum(h)for h in allg],sum(ok),q,
                   *[np.exp(y[u].mean()-y[v].mean())for u,v in [(~c&~m,c&~m),(~c&m,c&m),(~c,c)]],
                   len(jack),min(jack),max(jack),len(vals),sum(abs(np.log(v))>=abs(np.log(q))-1e-12 for v in vals)])
                if g=='KCNC1' and d=='KCNC2':
                    foldcheck('GSE215425',r,ref,q,c);done.append(('GSE215425',r))
    dump(path/'regional324.tsv','region target reference control_f loss_f control_m loss_m n_positive ratio female male pooled omit_valid omit_low omit_high arrangements as_extreme',a)
    _,paths=pinned()
    for s,c,x in design(paths,genes[:2]):
        for method in ['coding','all']:
            tot={g:sum(v for k,(u,j,w,v) in x.items()if u==g and (method=='all'or j=='protein_coding')) for g in genes[:2]}
            ratio=fold(tot['KCNC1']/tot['KCNC2'],c)
            if (s,method)in ref:foldcheck(s,method,ref,ratio,c);done.append((s,method))
            for g,v in tot.items():
                for kind in sorted(set(k for u,k,_,_ in x.values()if u==g and (method=='all'or k=='protein_coding'))):
                    y=sum(j for u,k,_,j in x.values()if g==u and k==kind)
                    b.append([s,method,g,kind,c.sum(),(~c).sum(),ratio,fold(v,c),fold(y,c),np.mean((y/v)[c]),np.mean((y/v)[~c])])
                if method=='coding':
                    for tx,(u,k,w,j) in x.items():
                        if k=='protein_coding'and u==g:
                            h=j/v
                            e.append([s,g,tx,min(j),fold(j,c),h[c].mean(),h[~c].mean(),h[~c].min()-h[c].max(),h[~c].max()-h[c].min()])
    assert coverage('tissue323',ref,done,required=['ratio'],available=next(iter(ref.values())))['status']=='complete'
    dump(path/'representation324.tsv','study scope gene biotype control loss ratio gene_fold type_fold control_fraction loss_fraction',b)
    dump(path/'isoform324.tsv','study gene transcript min_tpm ratio control_fraction loss_fraction min_shift max_shift',e)
def healthy(cache,p):
    cb.PROBES=list(dict.fromkeys(cb.PROBES+genes))
    h,mat,d=cb.load(cache)
    rows=[];seen=[]
    ref={(v['gate'],v['group'],v['age'],v['gene']):v for v in csv.DictReader(open(HERE/'cell315.tsv'),delimiter='\t') if v['gene']=='GAD1'}
    for tag,lab,x in cb.populations(h,mat):
        for age in ['p19','p25']:
            a=x&(h['Age']==age)
            pc=(mat['GRID2']+mat['PCP2'])>0
            both=(mat['GRID2']>0)&(mat['PCP2']>0)
            k=tag,lab,age,'GAD1';q=ref[k];seen.append(k)
            baseline('GAD1',sum(mat['GAD1'][a]),float(q['counts']),axes=[('profiles',sum(a))],reference_axes=[('profiles',int(q['cells']))],atol=1e-10,
                     settings=k,reference_settings=(q['gate'],q['group'],q['age'],q['gene']))
            for reg,hit in [('all',a),('either',a&pc),('both',a&both),('neither',a&~pc)]:
                if not hit.any():continue
                for gene in genes+['PCP2','GRID2']:
                    v=mat[gene][hit]
                    rows.append([tag,lab,age,reg,gene,sum(hit),sum(v),sum(v>0),v.sum()*1e6/d[hit].sum(),(v*1e6/d[hit]).mean()])
    assert coverage('cell315',ref,seen,required=['counts'],available=q)['status']=='complete'
    dump(p/'origin324.tsv','gate group age grid2_pcp2 gene cells counts detected pooled_cpm mean_cpm',rows)
if __name__=='__main__':
    check(Path(sys.argv[2]));healthy(Path(sys.argv[1]),Path(sys.argv[2]))
