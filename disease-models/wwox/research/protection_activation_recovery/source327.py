"""Public aggregate only. Run source327.py CACHE OUT with 322 mosaic and 326 inputs."""
from within322 import mosaic,weighted,EXTRA,L,G,load,ratio,dump,baseline,coverage,HERE,csv,sys,np,selection,Path
probe=['Clcn2','Slc12a5','Slc12a2','Gad2','Kcnc1','Kcnc2','Nptn','Gabrg2']
def rel(a,b):
    v=[ratio(x,y)for x,y in zip(b,a)]
    return np.array(v+[ratio(v[0],v[1])if np.isfinite(v[1]) else np.nan])
def nucleus(out):
    glia='HEPACAM MLC1 ALDH1L1 AQP4 GJA1 SLC1A2'.split()
    names,z,d,k,m,unique,st=load(list(dict.fromkeys(G+L+glia+[x.upper()for x in probe])))
    idx=lambda g:z[:,names.index(g)]
    gmask=sum((idx(g)>0).astype(int)for g in glia)
    lin=sum((idx(g)>0).astype(int)for g in L)
    h=m['inh']
    y=np.column_stack([idx(g.upper())for g in probe])
    other=sum(x.sum(1)>=2 for key,x in m.items() if key!='inh')
    refs={(int(t['bins']),int(t['min_depth']),int(t['threshold']),t['gene']):t for t in csv.DictReader(open(HERE/'cell326.tsv'),delimiter='\t')
          if t['group']=='inh' and t['gene']in [u.upper()for u in probe]}
    seen=[];rows=[]
    for rule in ['original','lineage','intersection']:
        for thr in [2,3]:
            for nb in (3,5,10):
                for floor in (500,1000,2000):
                    use=(other==0)&(d>=floor)
                    if rule!='lineage':use&=h.sum(1)>=thr
                    if rule!='original':use&=lin>=thr
                    if not use.any():continue
                    b=np.searchsorted(np.quantile(d[use],np.arange(1,nb)/nb),d,side='right')
                    if rule!='lineage':b=b*8+h@(2**np.arange(3))
                    for filter_,a in [('retain',use),('no_two',use&(gmask<2)),('no_hit',use&(gmask==0)),('match',use)]:
                        e=b if filter_!='match' else (b*2+(gmask>0))*4+(idx('SST')>0)*2+st[:,0]
                        cnt=[np.bincount(e[a&v],minlength=e.max()+1)for v in (~k,k)]
                        mass=np.minimum(*cnt)
                        if mass.sum()<2:continue
                        arms=[];raw=[];effective=[];cases=[]
                        for v,c in zip((~k,k),cnt):
                            i=np.where(a&v)[0];j=np.where(a&v&(mass[e]>0))[0]
                            w=mass[e[j]]/c[e[j]]/mass.sum()
                            assert np.isclose(w.sum(),1)
                            cp=(w/d[j])@y[j]*1e6
                            mx=np.stack([np.mean(y[sub]/d[sub,None],0)*1e6 for sub in (i,j)]+[cp])
                            selection(i,j,j,before=mx[0,0],restricted=mx[1,0],after=mx[2,0])
                            arms.append(mx);effective.extend([len(i),len(j)])
                            raw.append(y[j].sum(0))
                            cases.append((cp[None,:]-w[:,None]*y[j]*1e6/d[j,None])/(1-w[:,None]))
                        if rule=='original'and filter_=='retain':
                            for n,g in enumerate(probe):
                                sig=nb,floor,thr,g.upper()
                                if sig not in refs:continue
                                q=refs[sig]
                                for x,tag in zip(arms,('control_cpm','loss_cpm')):
                                    baseline(tag,x[2,n],float(q[tag]),axes=[('weight',mass.sum())],
                                        reference_axes=[('weight',int(q['support']))],settings=sig,reference_settings=sig,atol=1.1e-6)
                                seen.append(sig)
                        f=np.array([rel(arms[0][q],arms[1][q])for q in range(3)])
                        cut=np.vstack([rel(x,arms[1][2])for x in cases[0]]+[rel(arms[0][2],x)for x in cases[1]])
                        for j,g in enumerate(probe+['Clcn2_over_Slc12a5']):
                            u=cut[np.isfinite(cut[:,j]),j]
                            rr=[v[j]for v in raw]if j<len(probe)else['NA','NA']
                            rows.append([rule,thr,nb,floor,filter_,mass.sum(),*effective,g,*rr,*f[:,j],len(u),min(u,default=np.nan),max(u,default=np.nan)])
    assert coverage('cell326',refs,seen,required=refs,available=seen)['status']=='complete'
    dump(out/'stress327.tsv','selection threshold bins depth glia weight ctrl_selected ctrl_kept loss_selected loss_kept gene ctrl_umi loss_umi before restricted adjusted valid_deletions min_drop max_drop',rows)
def projected(cache,out):
    x,d,mice,lit,tg,gg,pv,col=mosaic(cache,'source327.sha256')
    y=np.column_stack([x[g]for g in probe])
    mask=sum((x[g]>0).astype(int)for g in EXTRA);add=mask+(x['Mlc1']>0)+(x['Hepacam']>0)
    ctrl=[gg.index(n)for n in ('Non_target','Safe_target')];loss=gg.index('Wwox')
    refs={(v['class'],v['rule'],v['control'],v['gene']):v for v in csv.DictReader(open(HERE/'projected322.tsv'),delimiter='\t') if v['gene']in probe}
    seen=[];rows=[];pairs=[]
    for rule in ['guide','depth','clean','cleaner','glial']:
        sub={}
        for cls,subset in [('PV',pv),('SST',~pv)]:
            k=subset&np.isin(tg,ctrl+[loss])
            if rule=='clean':k&=mask<2
            if rule=='cleaner':k&=mask==0
            if rule=='glial':k&=add==0
            keys=[mice[k],col('batch')[k],np.searchsorted(np.quantile(d[subset],np.arange(1,5)/5),d[k])]
            g=col('guideUMIs')
            if rule!='depth':keys.append(np.searchsorted(np.quantile(g[subset],[1/3,2/3]),g[k]))
            s=np.unique(np.column_stack(keys),axis=0,return_inverse=True)[1].ravel()
            ids,w,v=weighted(y[k]*1e6/d[k,None],np.ones(k.sum(),bool),tg[k],ctrl,s)
            i=np.flatnonzero(k)[ids];assert np.all(tg[i]==loss)
            h=np.average(v,axis=0,weights=w)
            a=np.unique(mice[i]);lm=np.array([lit[i[mice[i]==j][0]]for j in a])
            mat=np.stack([np.average(v[mice[i]==j],axis=0,weights=w[mice[i]==j])for j in a])
            sub[cls]={j:(m,l)for j,m,l in zip(a,mat,lm)}
            for t,arm in [(1,'N'),(2,'S')]:
                def change(z):return rel(z[t],z[0])
                f=change(h);f2=change(mat.mean(0));f3=change(np.mean([mat[lm==l].mean(0) for l in np.unique(lm)],axis=0))
                drop=np.array([change(mat[lm!=l].mean(0))for l in np.unique(lm)])
                for j,g in enumerate(probe+['Clcn2_over_Slc12a5']):
                    sig=cls,rule,arm,g
                    if sig in refs:
                        q=refs[sig]
                        for tag,val in [('weighted',f[j]),('equal_mouse',f2[j]),('equal_litter',f3[j])]:
                            baseline(tag,val,float(q[tag]),axes=[('n',len(i)),('mice',len(a))],
                              reference_axes=[('n',int(q['profiles'])),('mice',int(q['mice']))],settings=sig,reference_settings=sig,atol=1.1e-6)
                        seen.append(sig)
                    rows.append([cls,rule,arm,g,len(i),len(a),len(np.unique(lm)),sum(y[i,j])if j<len(probe)else 'NA',f[j],f2[j],f3[j],drop[:,j].min(),drop[:,j].max()])
        a=sorted(sub['PV'].keys()&sub['SST'].keys())
        lm=np.array([sub['PV'][z][1]for z in a])
        for t,arm in [(1,'N'),(2,'S')]:
            def contrast(keep):
                def bycls(c):
                    y=np.mean([sub[c][z][0]for z,k in zip(a,keep)if k],0)
                    return rel(y[t],y[0])
                u=bycls('PV');v=bycls('SST')
                return u,v,np.array([ratio(p,q)for p,q in zip(u,v)])
            u,v,f=contrast(np.ones(len(a),bool));omit=np.stack([contrast(lm!=l)[2]for l in np.unique(lm)])
            for j,g in enumerate(probe+['Clcn2_over_Slc12a5']):
                pairs.append([rule,arm,g,len(a),len(np.unique(lm)),u[j],v[j],f[j],min(omit[:,j]),max(omit[:,j])])
    assert coverage('projected322',refs,seen,required=refs,available=seen)['status']=='complete'
    dump(out/'mosaic327.tsv','class rule control gene profiles mice litters guide_umi weighted equal_mouse equal_litter min_drop max_drop',rows)
    dump(out/'paired327.tsv','rule control gene mice litters pv sst pv_over_sst min_drop max_drop',pairs)
if __name__=='__main__':
    cache,out=map(Path,sys.argv[1:]);nucleus(out);projected(cache,out)
