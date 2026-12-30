"""Recalculate nonhuman source contrasts. An entire trace is one technical observation."""
from slice_check import read,sha,write,Path,sys,np

def run(path):
    assert sha(path)=='2735a0fc8f4cbd28300ebada134a409da4d22bb49fe9ffb47e61812a90145811'
    (a,b,c,d,e,f,g,h)=list(read(path,range(10,18)))
    assert [s for s,_ in (a,b,c,d,e,f,g,h)]==['Fig 3C','Fig 3E','Fig 3F','Fig 4A','Fig 4B','Fig 4C','Fig 4E','Fig 4F']
    effects=[]
    def ratio(model,name,u,v):
        av=np.mean(u);bv=np.mean(v)
        assert np.isfinite(av) and av>0 and np.isfinite(bv)
        effects.append((model,name,len(u),len(v),av,bv,bv/av,min(u),max(u),min(v),max(v)))
    def vec(term,col,i,n):
        return np.array([term[1][col+str(j)]for j in range(i,i+n)])
    for term,name,start in [(d,'RNA',5),(e,'protein',5),(g,'assembled',6)]:
        ratio('sh',name,vec(term,'C',start,4),vec(term,'D',start,4))
    (_,mouse),=read(path,[9])
    for col,name in zip('EFG',('total','insensitive','sensitive')):
        ratio('FAD',name,vec(('',mouse),col,5,4),vec(('',mouse),col,9,6))
    for col,name in zip('DEF',('total','insensitive','sensitive')):
        ratio('sh',name,vec(f,col,4,5),vec(f,col,9,5))
    assert np.allclose(vec(f,'D',4,10)-vec(f,'E',4,10),vec(f,'F',4,10),atol=.0002)
    ratio('FAD','assembled_percent',vec(a,'C',5,5),vec(a,'D',5,5))
    for i,j in zip('CEGIKMOQS','DFHJLNPRT'):
        ratio('FAD',b[1][i+'4'],vec(b,i,6,6),vec(b,j,6,5))
    write('pump_abundance','model measure ref_n test_n ref_mean test_mean ratio ref_min ref_max test_min test_max',effects)

    traces=[];contrasts=[];allcurves=[]
    for model,sheet,end,indices in [('sh',h,27,[2,10,16,18,20,24]),('FAD',c,37,[2,11,20,24,28,33])]:
        cols=['']+list('ABCDEFGHIJKLMNOPQRSTUVWXYZ')+['A'+i for i in 'ABCDEFGHIJK']
        time=vec(sheet,'A',3,51)
        assert np.array_equal(time,np.arange(0,501,10))
        arms=[]
        for i,j in zip(indices,indices[1:]+[end+1]):
            x=np.stack([vec(sheet,k,3,51) for k in cols[i:j]])
            assert (x[:,10]==100).all()
            arms.append(x)
            allcurves.extend(x)
        for t0 in [100,0,90,110]:
          for t1 in [200,400,500]:
            quench=[100*(1-x[:,t1//10]/x[:,t0//10]) for x in arms]
            for label,idx in [('ATP',0),('noATP',2),('blocked',4)]:
                u,v=quench[idx:idx+2]
                traces.append((model,t0,t1,label,len(u),len(v),u.mean(),v.mean(),min(u),max(u),min(v),max(v)))
                change=np.zeros(2) if idx==0 else np.array([u.mean(),v.mean()])
                ref,loss=np.array([x.mean() for x in quench[:2]])-change
                contrasts.append((model,t0,t1,label if idx else 'none',ref,loss,loss-ref))
    assert len(set(tuple(x) for x in allcurves))==len(allcurves)
    write('pump_traces','model start end arm ref_n test_n ref_mean test_mean ref_min ref_max test_min test_max',traces)
    write('pump_background','model start end subtract ref test delta',contrasts)
if __name__=='__main__':run(Path(sys.argv[1]))
