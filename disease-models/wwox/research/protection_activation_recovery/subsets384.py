"""Public UCSC mosaic. Same 383 selection except where stated. CACHE OUT.
Keep the same source mice across PV, Sst and Lamp5. Do not equate group with finer subclass."""
from shared383 import *
def main(c,out):
    gs,lab,a,d,x,src,lit,cat,ctx,hip,exc,inh,pv,th,nn=fetch(c)
    fields={v["name"]:v for v in json.loads((c/'dataset.json').read_text())["metaFields"]}
    labels=np.array([v[0].split()[1]if len(v[0].split())>1 else '-'for v in fields['predicted_subclass']['valCounts']])[cat[:,3]]
    f=lambda g:x[:,gs.index(g)]
    genes=['Mpc2','Mpc1','Slc2a3','Slc16a7','Gad1','Gad2','Slc32a1','Kcnb1','Kcnc1']
    data=np.column_stack([*[f(g)for g in genes],d,f('Mpc1'),f('Gad1')+f('Gad2')])
    tables=[];detail=[]
    for bins in (1,5,10):
        y=support(ctx&inh&~pv,cat,a,d,bins)
        pp=support(ctx&pv,cat,a,d,bins)
        ss=[s for s in y if labels[s[0][0]]=='Sst']
        ll=[s for s in y if labels[s[0][0]]=='Lamp5']
        for policy in ['overlap','closest','within5']:
            def narrow(groups):
                if policy=='overlap':return groups
                result=[]
                for t in groups:
                    avail=[list(q)for q in t[1:]]
                    new=[[],[],[]]
                    for wi in sorted(t[0],key=lambda i:(d[i],i)):
                        if not all(avail):break
                        near=[min(v,key=lambda i:(abs(np.log(d[i]/d[wi])),i))for v in avail]
                        if policy=='within5' and any(abs(np.log(d[i]/d[wi]))>np.log(1.05)for i in near):continue
                        for z,ii in zip(new,[wi,*near]):z.append(ii)
                        for v,ii in zip(avail,near):v.remove(ii)
                    if new[0]:result.append([np.array(q)for q in new])
                return result
            parts=[blocks(narrow(s),src,lit,data)for s in (pp,ss,ll)]
            for label,idx in [('PV_Sst_Lamp5',[0,1,2]),('PV_Sst',[0,1]),('PV_Lamp5',[0,2])]:
                ids=sorted(set.intersection(*[set(parts[k])for k in idx]))
                if len(ids)<2:continue
                names,g=np.unique([parts[0][j][0]for j in ids],return_inverse=True)
                n=len(ids);l=len(names)
                h=np.stack([[parts[k][j][1] for j in ids] for k in idx])
                sizes=np.array([[parts[k][j][2]for j in ids]for k in idx])
                tagged=[int(sum(parts[k][j][3][0]for j in ids))for k in idx]
                for mode in ('overlap','equal_source'):
                    b=h if mode=='overlap' else h/sizes[:,:,None,None]
                    one=np.stack([b[:,g==j].sum(1)for j in range(l)])
                    full=one.sum(0)
                    agg=np.concatenate([full[None],full[None]-one,one],0)
                    for den,dx in [('depth',-3),('Mpc1',-2),('Gad1+Gad2',-1)]:
                        for gi,gname in enumerate(genes):
                            if gi and den!='depth':continue
                            with np.errstate(divide='ignore',invalid='ignore'):
                                f0=agg[:,:,:,gi]/agg[:,:,:,dx]
                                for ref,u,v in [('W/N',0,1),('W/S',0,2),('S/N',2,1)]:
                                    ratio=f0[:,:,u]/f0[:,:,v]
                                    for j,t in enumerate(idx[1:],1):
                                        q=ratio[:,0]/ratio[:,j]
                                        loo=q[1:l+1];loo=loo[np.isfinite(loo)&(loo>0)]
                                        sl=q[l+1:];sl=sl[np.isfinite(sl)&(sl>0)]
                                        vals=[ratio[0,0],ratio[0,j],q[0],min(loo,default=np.nan),max(loo,default=np.nan)]
                                        tables.append([label,('PV','Sst','Lamp5')[t],bins,policy,mode,n,l,tagged[0],tagged[j],den,gname,ref,*[round(x,6)if np.isfinite(x)else 'NA'for x in vals],len(loo),len(sl),sum(sl<1)])
    with (out/'subsets384.tsv').open('w')as f0:
        wr=csv.writer(f0,delimiter='\t',lineterminator='\n');wr.writerow('panel vs bins policy weighting mice litters taggedPV taggedOther denominator gene control PV Other relative lo hi valid_omissions litters_defined below'.split());wr.writerows(tables)
if __name__=='__main__':main(*map(Path,sys.argv[1:]))
