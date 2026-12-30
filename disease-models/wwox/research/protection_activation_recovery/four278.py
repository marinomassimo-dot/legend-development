"""Public Wwox mosaic. Exactly how informative are four positive RNA calls?
python3 four278.py CACHE OUTPUT. No imputed cells. CIs from 8 litters are descriptive.
"""
from paired278 import reader,Path,sys,dump,np,prior,support,json
from scipy.stats import hypergeom
def run(q,out):
    gs,arm,a,d,x,src,lit,cat,ctx,hip,exc,inh,pv,th,nn=reader(q)
    sub=np.array([v[0]for f in json.loads((q/'dataset.json').read_text())['metaFields']if f['name']=='predicted_subclass' for v in f['valCounts']])[cat[:,3]]
    regions={'PV':ctx&pv,'Sst':ctx&(sub=='053 Sst Gaba'),'ctxE':ctx&exc,'hipI':hip&inh,'hipE':hip&exc}
    rows=[];unc=[]
    rng=np.random.default_rng(20261230)
    for k,zone in regions.items():
        for bins in (5,1,10):
            sets=support(zone,cat,a,d,bins)
            lt=np.unique([lit[s[0][0]]for s in sets])
            wt=np.array([min(map(len,z))for z in sets])
            if not len(lt):continue
            u=np.zeros((len(lt),3,5))
            for j,label in enumerate(arm):
                density=np.array([1.0]);nd=0;mixed=0;sup=0;nc=0;obs=0
                low=high=0
                for w,z in zip(wt,sets):
                    ix=z[j];n=len(ix);nc+=n
                    g,h,f,t=[x[ix,gs.index(s)]>0 for s in ('Grin1','Grin2d','Ckmt1','Slc6a8')]
                    r=g&h;s=f&t
                    a1=r.sum();a2=s.sum();y=(r&s).sum();obs+=y
                    bot=max(0,a1+a2-n);top=min(a1,a2)
                    low+=bot;high+=top
                    if top>bot:
                        p=hypergeom.pmf(np.arange(bot,top+1),n,a1,a2)
                        density=np.convolve(density,p)
                        nd+=1;mixed+=n;sup+=w
                    t0=np.where(lt==lit[ix[0]])[0][0]
                    u[t0,j]+=w*np.array([1,r.mean(),s.mean(),(r&s).mean(),(x[ix,gs.index('Wwox')]>0).mean()])
                assert np.isclose(density.sum(),1) and len(density)==high-low+1
                lo,hi=np.searchsorted(np.cumsum(density),[.025,.975])+low
                rows.append([k,bins,label,len(sets),nc,wt.sum(),nd,mixed,sup,low,high,obs,lo,hi,density[obs-low:].sum(),density[:obs-low+1].sum()])
            sums=u.sum(0)
            bw=rng.multinomial(len(lt),[1/len(lt)]*len(lt),20000)
            res=np.einsum('ij,jkl->ikl',bw,u)
            for ref in (1,2):
                for i,tag in enumerate(['receptor','reserve','four','Wwox'],1):
                    est=sums[:,i]/sums[:,0]
                    delta=(res[:,0,i]-res[:,ref,i])/res[:,0,0]
                    pos=sums-u
                    loo=(pos[:,0,i]-pos[:,ref,i])/pos[:,0,0]
                    unc.append([k,bins,arm[ref],tag,len(lt),wt.sum(),est[0],est[ref],est[0]-est[ref],*np.quantile(delta,[.025,.975]),min(loo),max(loo)])
    dump(out/'exact278.tsv','region bins group strata cells depth_weight variable variable_n variable_weight min_possible max_possible observed q025 q975 tail_ge tail_le',rows)
    dump(out/'unc278.tsv','region bins reference marker litters support guide_detection control_detection diff boot025 boot975 loo_min loo_max',unc)
if __name__=='__main__':run(Path(sys.argv[1]),Path(sys.argv[2]))
