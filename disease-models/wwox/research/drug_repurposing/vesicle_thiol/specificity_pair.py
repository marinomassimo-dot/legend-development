"""Empirical search-space check among perturbation labels. Post hoc, no p-values."""
from empirical import *
def ranks(values):
    out=np.ones_like(values)
    for i,x in enumerate(values.T):
        OK=np.isfinite(x)
        if OK.any():out[OK,i]=np.searchsorted(np.sort(x[OK]),x[OK],side='right')/OK.sum()
    return out
def screens(f,cols,mods,gs,r,mode,which):
    exposure=cols.index('Gpx1');summary=cols.index('m_synthesis')
    lo=ranks(r)
    if mode=='either':lo=np.minimum(lo,ranks(-r))
    coupled=np.maximum(lo[:,exposure],lo[:,summary])
    fields=[(cols.index(k),[cols.index(g) for g in gs if g not in v]) for k,v in mods.items()]
    other=np.column_stack([np.maximum(lo[:,j],lo[:,ks].min(1)) for j,ks in fields]).min(1)
    assert (other<=coupled).all()
    def above(z,y):
        return int((z<=y).sum()-1)
    return [mode,which,len(r)-1,len(mods),len(gs),sum(len(k)for _,k in fields),
            *[lo[f,h]for h in (summary,exposure)],
            coupled[f],other[f],above(coupled,coupled[f]),above(other,coupled[f]),above(other,other[f])]
def main(cache):
 a=Whole(cache)
 mods={'m_'+k:gs for k,gs in pan.items() if k!='other' and len(gs)>1 and set(gs)<=set(a.raw)}
 genes=list(a.raw)
 data={**a.raw,**{k:a.read[k]for k in mods}}
 cols=list(data);a.y=np.column_stack(list(data.values()))*(1e6/a.dep[:,None])
 out=[];cont=[]
 for bins,state in [(5,False),(10,False),(5,True)]:
    for label,info,v in a.estimate(bins,state):
        f=a.g
        ok=(info[:,2]>=.75*info[f,2])&(info[:,2]<=1.25*info[f,2])&(np.abs(info[:,3]-info[f,3])<=7)&(np.abs(info[:,4]-info[f,4])<=1)
        r=ratio(v[:,0],v[:,1:].mean(1))
        if bins==5 and not state and label=='mass':
            assert np.isclose(r[f,cols.index('Gpx1')],.5292350966)
            for i,g in enumerate(a.names):
                if g not in cols or info[i,2]<1:continue
                h=cols.index(g);x=r[i,h];ref=r[ok&(np.arange(len(ok))!=i),h]
                usable=ref[np.isfinite(ref)]
                cont.append([g,int(ok[i]),*map(int,info[i]),*clear(v[i,:,h]),*clear([x]),len(usable),int((usable<=x).sum()) if np.isfinite(x) else None,*clear(r[i,[cols.index(k)for k in ('m_synthesis','Gpx1')]])])
        subsets={'comparable':ok, 'tighter':ok&(abs(info[:,2]-info[f,2])<=12)&(abs(info[:,3]-info[f,3])<=4),'all':info[:,2]>0}
        for description,q in subsets.items():
            pos=int(q[:f].sum())
            for which,m,g in [('screen',mods,genes),('no_direct',mods,[g for g in genes if g not in set(a.names)])]:
                if which=='no_direct':
                    m={k:v for k,v in mods.items() if not set(v)&set(a.names)}
                    # Preserve the question of interest, even when a constituent has a perturbation.
                    m['m_synthesis']=mods['m_synthesis']
                    if 'Gpx1' not in g:g.append('Gpx1')
                for side in ['lower','either']:
                    out.append([bins,int(state),label,description,*screens(pos,cols,m,g,r[q],side,which)])
    print(bins,state,flush=True)
 write('search_penalty','bins state weight reference tail family others modules singles pairs rank_syn rank_gpx pair_threshold best_threshold fixed_hits any_at_pair any_at_best',out)
 write('own_label','gene within_support eligible kept weight mice litters mean_label mean_NT mean_ST relative others at_or_below synthesis Gpx1',cont)
if __name__=='__main__':main(Path(sys.argv[1]))
