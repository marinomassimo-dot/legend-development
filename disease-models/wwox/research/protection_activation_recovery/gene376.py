"""Public mouse TPM comparison. Run from repository root with r92.gtf.gz and an output path."""
from branch276 import design,pinned,np,gzip,Path,sys,re
from work373 import dump
from scipy.optimize import linprog
from collections import defaultdict,Counter
import hashlib
def coding(gtf):
    assert hashlib.sha256(gtf.read_bytes()).hexdigest()=='2d60a8dd1ce98c88dbd4419f40044ecd55f0faa644d2da233683f827641d4b6b'
    ids=defaultdict(set);cds=Counter()
    with gzip.open(gtf,'rt')as f:
        for line in f:
            if '\tCDS\t' not in line and '\ttranscript\t' not in line:continue
            u=line.split('\t')
            if 'transcript_biotype "protein_coding";' not in u[8]:continue
            t=re.search('transcript_id "([^"]+)',u[8])[1]
            if u[2]=='CDS':cds[t]+=int(u[4])-int(u[3])+1
            if u[2]=='transcript':
                q=re.search('gene_name "([^"]+)',u[8])
                if q:ids[q[1].upper()].add(t)
    return {g:sorted(v,key=cds.get) for g,v in ids.items()if len(v)==2 and all(t in cds for t in v) and len({cds[t]for t in v})==2},cds
markers='PVALB SYT2 KCNC2 GAD1 GAD2 SLC32A1 SNAP25 AQP4 MBP ACAN NPTX2 SST'.split()
def lfit(x,y):
    # bounded increasing two-source mixture of isoform fractions including a no-marker case.
    a=np.stack([np.ones(len(y)),x],1)
    mat=np.vstack([np.column_stack([a,-np.ones(len(y))]),np.column_stack([-a,-np.ones(len(y))]),[1,1,0]])
    z=linprog([0,0,1],A_ub=mat,b_ub=np.r_[y,-y,1],bounds=(0,None),method='highs')
    assert z.success
    return z.x
def fit(x,y):
    # fit by minimum squared error in triangle a>=0, b>=0, a+b<=1
    opts=[(np.mean(y),0)]
    if np.ptp(x)>1e-12:
        a,b=np.linalg.lstsq(np.column_stack([np.ones(len(y)),x]),y,rcond=None)[0]
        if a>=0 and b>=0 and a+b<=1:opts.append((a,b))
        opts.append((0,min(1,np.dot(x,y)/np.dot(x,x))))
        c=1-x
        b=np.clip(np.dot(1-y,c)/np.dot(c,c),0,1)
        opts.append((1-b,b))
    return min(opts,key=lambda p:np.mean((p[0]+p[1]*x-y)**2))
def mixture(data,out):
    r=[]
    for site,ds in [('hippo',data[:3]),('cortex',data[3:]),('pooled',data)]:
        def exp(g):
            return np.concatenate([sum(v for gene,k,_,v in x.values()if gene==g and k=='protein_coding')for st,c,x in ds])
        tt=exp('KCNC1');y=np.concatenate([x['ENSMUST00000160433'][3]for st,c,x in ds])/tt
        ctrl=np.concatenate([c for st,c,x in ds])
        for mk in ['constant']+markers:
            zz=exp(mk)/tt if mk!='constant'else np.zeros_like(y)
            full=zz/max(1e-12,np.max(zz));a,b,e=lfit(full,y)
            test=[];excess=0
            for i in range(len(y)):
                keep=np.arange(len(y))!=i
                h=zz/max(1e-12,np.max(zz[keep]))
                v,w=fit(h[keep],y[keep])
                pred=v+w*h[i]
                excess+=int(pred>1)
                test.append(min(1,pred))
            err=np.array(test)-y
            r.append([site,mk,len(y),a,b,e,np.mean(abs(err)),np.sqrt(np.mean(err*err)),err[ctrl].mean(),err[~ctrl].mean(),excess])
    dump(out/'mixture376.tsv','region marker n intercept slope max_error loo_mae loo_rmse mean_error_control mean_error_loss clipped',r)
def run(gtf,out):
    ids,cds=coding(gtf)
    _,paths=pinned()
    data=list(design(paths,set(ids)|set(markers)))
    mixture(data,out)
    genes=[g for g,v in sorted(ids.items())if all(t in x and x[t][0]==g and x[t][1]=='protein_coding' and min(x[t][3])>0 and x[t][2]>0 for t in v for _,c,x in data)]
    assert ids['KCNC1']==['ENSMUST00000025202','ENSMUST00000160433']
    study=[];omission=[];stats=[];high=np.ones(len(genes),bool)
    for st,c,x in data:
        s,l=np.array([[x[t][3]for t in ids[g]]for g in genes]).transpose(1,0,2)
        d=np.log2(l/s)
        def delta(z,w):return z[:,~w].mean(1)-z[:,w].mean(1)
        study.append(delta(d,c))
        omission.append(np.max([delta(np.delete(d,j,1),np.delete(c,j))for j in range(len(c))],axis=0))
        stats.extend([np.log2(s[:,c]+l[:,c]).mean(1),d[:,c].mean(1)])
        high&=(np.minimum(s,l).min(1)>=1)
    stats.extend(np.log2([[cds[t],data[0][2][t][2]]for g in genes for t in ids[g]]).reshape(len(genes),4).T)
    stat=np.column_stack(stats);i=genes.index('KCNC1')
    dist=np.linalg.norm((stat-stat[i])/stat.std(0),axis=1)
    fx=np.stack(study,axis=1);om=np.stack(omission,axis=1)
    ix=[j for j in np.argsort(dist,kind='stable')if i!=j]
    out1=[]
    for group,jj in [('all',ix),('near100',ix[:100]),('each_ge1',[j for j in ix if high[j]])]:
        a=fx[jj];b=om[jj]
        out1.append([group,len(genes),int(high[i]),len(jj),int(sum(a.max(1)<0)),int(sum(b.max(1)<0)),int(sum(a.max(1)<=fx[i].max())),int(sum((a<=fx[i]).all(1))),int(sum(b.max(1)<=om[i].max())),np.median(a.max(1)),*fx[i],om[i].max()])
    dump(out/'background376.tsv','set total target_ge1 peers co_decrease stable weakest_at_least all_at_least stable_at_least median_weakest target_S N null cortex target_max_omit',out1)
    dump(out/'peers376.tsv','gene distance min1 S N null cortex max_omit',[[genes[j],dist[j],int(high[j]),*fx[j],om[j].max()]for j in [i]+ix[:100]])
if __name__=='__main__':run(*map(Path,sys.argv[1:]))
