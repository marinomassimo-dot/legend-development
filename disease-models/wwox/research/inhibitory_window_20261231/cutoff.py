"""Cross-block background thresholds on synthetic signals. Deliberately separate discovery from evaluation."""
from onset import Path,np,sys,observations,mix,synth,wave,jump,ms,save
from math import ceil
def models(s):
    v=synth(s)
    u=max(v['reference'])/max(wave())
    v['spread']=.5*(v['reference']+u*np.mean([wave(i)for i in range(40,81)],axis=0))
    return v
def run(folder,out):
    tests=[]
    bg=[mix(observations(folder,l,h)[1],'all')for l,h in [(1,32),(33,100)]]
    for i,bl in enumerate(bg):
        test=bg[1-i]
        for rule in ('fixed','search'):
            f=lambda x:jump(x).max(1) if rule=='search'else jump(x)[:,35]
            blanks=f(bl)
            threshold=sorted(blanks)[ceil(.8*len(bl))-1]
            for s in (1.5,3,6):
                for name,v in models(s).items():
                    score=f(test+v)
                    hits=score>threshold
                    t={'early':25,'timing':60,'beyond':110}.get(name)
                    found='-'
                    if t is not None:
                        a=ms[jump(test+v).argmax(1)]if rule=='search' else 60
                        found=sum(hits&(np.abs(a-t)<=5))
                    tests.append([len(bl),len(test),rule,round(threshold,6),sum(blanks>threshold),s,name,
                                  sum(hits),found,sum(score>f(test)+1e-8)])
    save(out/'cutoff.tsv','calibration test rule cutoff_pA false_in_cal scale input detected within5 beats_blank',tests)
if __name__=='__main__':run(Path(sys.argv[1]),Path(sys.argv[2]))
