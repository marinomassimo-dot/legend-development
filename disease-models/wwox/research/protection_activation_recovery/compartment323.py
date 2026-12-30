"""Public aggregate only. Run compartment323.py OUT at repository root with 305, 308 and 321 inputs."""
from lineage321 import L,G,load,ratio,dump,baseline,coverage,HERE,csv,sys,np,Path
from receptor308 import readtissue,counts,REGIONS
genes='KCNC1 KCNC2 GAD1 GAD2 SLC32A1 GABRA1 GABRG2 PVALB SYT2'.split()
def sources():
    for s,m,x,c,_ in readtissue(genes):
        yield s,m,x,c,np.zeros_like(c)
    seq,matrix=counts()
    for r in REGIONS:
        take=np.array([i.startswith(r+'_')for i in seq])
        use=np.array(seq)[take]
        c=np.array(['P47T/P47T'not in s for s in use])
        sex=np.array(['_M'in s for s in use])
        yield 'GSE215425',r,{g:matrix[g][take]for g in genes},c,sex
def tissue(out):
    refs={(u['study'],int(u['column']),g):(u[g],u['group']) for u in csv.DictReader(open(HERE/'libraries305.tsv'),delimiter='\t')for g in genes[:7]}
    extra={(u['study'],u['method']):u for u in csv.DictReader(open(HERE/'context308.tsv'),delimiter='\t') if u['target']=='GABRA1' and u['denominator']=='GABRG2'}
    seen=[];aux=[];rows=[]
    for s,m,x,c,sex in sources():
        if m=='coding':
            for j in range(len(c)):
                for g in genes[:7]:
                    k=(s,j+1,g);v,grp=refs[k]
                    baseline(g,x[g][j],float(v),axes=[('library',1)],reference_axes=[('library',1)],
                          settings=('control' if c[j]else 'loss',k),reference_settings=(grp,k),atol=1.1e-6)
                    seen.append(k)
        for g,r in [('GABRA1','GABRG2'),('KCNC1','KCNC2'),('GAD2','GAD1'),('SLC32A1','GAD1'),('KCNC1','PVALB'),('KCNC1','SYT2'),('KCNC2','SYT2')]:
            def one(keep):
                if min(x[g][keep].min(),x[r][keep].min())<=0:return np.nan
                z=np.log(x[g][keep]/x[r][keep]);t=[]
                for b in np.unique(sex):
                    u=sex[keep]==b;v=c[keep]
                    if not (u&v).any() or not (u&~v).any():return np.nan
                    t.append(z[u&~v].mean()-z[u&v].mean())
                return np.exp(np.mean(t))
            f=one(np.ones(len(c),bool));omit=[one(k)for k in ~np.eye(len(c),dtype=bool)]
            ok=[v for v in omit if np.isfinite(v)]
            row=[s,m,g,r,c.sum(),(~c).sum(),min(x[g]),min(x[r]),f,len(ok),min(ok,default=np.nan),max(ok,default=np.nan)]
            if g=='GABRA1':
                h=s,m;pr=extra[h]
                for lab,val in zip(('relative','valid_omissions','low','high'),row[-4:]):
                    if pr[lab]=='NA':
                        assert not np.isfinite(val) and row[4:6]==[int(pr['control']),int(pr['loss'])]
                        continue
                    baseline(lab,val,float(pr[lab]),axes=[('control',c.sum()),('loss',(~c).sum())],
                          reference_axes=[('control',int(pr['control'])),('loss',int(pr['loss']))],settings=h,reference_settings=h,atol=1.1e-6)
                aux.append(h)
            rows.append(row)
    assert coverage('libraries305',refs,seen,required=genes[:7],available=x)['status']=='complete'
    assert coverage('context308',extra,aux,required=['relative','low','high'],available=pr)['status']=='complete'
    dump(out/'tissue323.tsv','study region_or_method numerator denominator control loss min_num min_den ratio valid single_low single_high',rows)
def nuc(out):
    name,z,d,k,m,unique,st=load(G+L)
    idx=lambda g:z[:,name.index(g)]
    y=np.column_stack([idx(g) for g in genes[:5]]).astype(float)
    ref={(v['group'],v['gene']):v for v in csv.DictReader(open(HERE/'lineage321.tsv'),delimiter='\t')
         if v['group']=='lineage'and v['threshold']=='2'and v['match']=='depth'and v['bins']=='5'and v['depth']=='500'and v['gene']in genes[:5]}
    seen=[];out1=[];out2=[]
    for depth in (0,500,1000):
        use=d>=max(depth,1)
        for gate in ('lineage','original'):
            flags={a:b.sum(1)>=2 for a,b in m.items()}
            if gate=='lineage':flags['inh']=(z[:,len(G):len(G+L)]>0).sum(1)>=2
            n=sum(flags.values())
            groups={a:v&(n==1)for a,v in flags.items()}
            groups.update(other=n==0,mixed=n>1)
            assert np.all(sum(groups.values())==1)
            for measure in ('UMI','profile'):
                f=np.stack([d,np.ones_like(d)])[int(measure=='profile')]
                a=[];b=[]
                for lab,mask in groups.items():
                    spec=[];shares=[];row=[depth,gate,measure,lab]
                    for loss in (~k,k):
                        sub=use&mask&loss
                        assert sub.any()
                        shares.append(f[sub].sum()/f[loss&use].sum())
                        spec.append(np.average(y[sub]*1e6/d[sub,None],axis=0,weights=f[sub]))
                        row+=[sub.sum(),shares[-1],*y[sub].sum(0).astype(int)]
                    if depth==500 and gate=='lineage'and lab=='inh'and measure=='UMI':
                        for j,g in enumerate(genes[:5]):
                            key=gate,g;v=ref[key]
                            for tag,off in [('ctrl',4),('loss',11)]:
                                baseline(tag,row[off+2+j],float(v[tag+'_UMI']),axes=[('profiles',row[off])],
                                         reference_axes=[('profiles',int(v[tag+'_kept']))],settings=key,reference_settings=key,atol=0.)
                            seen.append(key)
                    out1.append(row+[ratio(ratio(spec[1][0],spec[1][1]),ratio(spec[0][0],spec[0][1]))])
                    a.append(shares);b.append(spec)
                a,b=np.array(a).T,np.array(b).transpose(1,0,2)
                assert np.allclose(a.sum(1),1)
                def q(weights,profile):
                    e=weights@profile
                    return e[0]/e[1]
                for i,loss in enumerate((~k,k)):
                    z0=np.average(y[loss&use]*1e6/d[loss&use,None],axis=0,weights=f[loss&use])
                    assert np.allclose(a[i]@b[i],z0)
                c=q(a[0],b[0]);l=q(a[1],b[1])
                out2.append([depth,gate,measure,l/c,q(a[1],b[0])/c,l/q(a[1],b[0]),q(a[0],b[1])/c,l/q(a[0],b[1]),q(a.mean(0),b[1])/q(a.mean(0),b[0])])
    assert coverage('lineage321',ref,seen,required=['ctrl_UMI','loss_UMI'],available=v)['status']=='complete'
    dump(out/'sources323.tsv','min_depth gate weighting group '+' '.join(tag+'_'+s for tag in ('ctrl','loss')for s in ['n','share',*genes[:5]])+' relative',out1)
    dump(out/'account323.tsv','min_depth gate weighting overall mix_first residual_after_mix residual_first mix_after_residual common_mix',out2)
if __name__=='__main__':nuc(Path(sys.argv[1]));tissue(Path(sys.argv[1]))
