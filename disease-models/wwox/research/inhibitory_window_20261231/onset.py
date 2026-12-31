"""Known jump vs searched jump on measured nominally unconnected contrasts."""
from injection import np,sys,Path,save,observations,mix,synth,wave,t
ms=np.arange(25,111)
def jump(x):
    j=(ms+450)*5
    sums=np.cumsum(np.pad(x,[(0,0)]*(x.ndim-1)+[(1,0)]),axis=-1)
    return (sums[...,j+25]-2*sums[...,j]+sums[...,j-25])/25

def run(folder,out):
    results=[]
    for group,lo,hi in [('calibration',33,100),('earlier',1,32)]:
        bg=mix(observations(folder,lo,hi)[1],'all')
        for s in [1.5,3,6]:
            mod=synth(s)
            unit=max(mod['reference'])/max(wave())
            mod['spread']=.5*(mod['reference']+unit*np.mean([wave(i)for i in range(40,81)],axis=0))
            assert abs(mod['spread'].sum()/mod['reference'].sum()-1)<1e-6
            fixed=int(np.where(ms==60)[0][0])
            threshold=jump(mod['timing']-mod['amount'])[fixed]/2
            for k,v in mod.items():
                scores=jump(bg+v)
                true={'timing':60,'early':25,'beyond':110}.get(k)
                idx=np.argmax(scores,1)
                for rule,y in [('known60',scores[:,fixed]),('search',scores.max(1))]:
                    passed=y>=threshold
                    precision='-'
                    if true is not None:
                        picked=ms[idx] if rule=='search' else 60
                        precision=sum(passed & (np.abs(picked-true)<=5))
                    results.append([group,s,rule,k,len(bg),round(threshold,6),sum(passed),precision,
                                    round(np.median(y),6),round(np.median(jump(bg)[:,fixed]),6)])
    save(out/'onset.tsv','block scale rule input experiments cutoff_pA detected within5 median_pA noinput_at60',results)
if __name__=='__main__':run(Path(sys.argv[1]),Path(sys.argv[2]))
