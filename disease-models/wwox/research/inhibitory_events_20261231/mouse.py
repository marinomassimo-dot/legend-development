"""Mouse-paired descriptive comparisons. No trials promoted to animals."""
from weak import *
from collections import defaultdict
def pairs(table):
 d=defaultdict(list)
 for r in table:
    d[r['mouse'],r['area'],r['subset'],r['condition'],r['window']].append(r)
 out=[]
 for k,v in d.items():
    out.append(dict(zip(('mouse','area','subset','condition','window'),k))|dict(sessions=len(v),units=sum(int(x['n'])for x in v))|{q:round(np.mean([float(r[q])for r in v]),8)for q in ('p','blank','dp','dc','auc')})
 return out
def sums(a):
 d=defaultdict(dict)
 for x in a:d[x['area'],x['subset'],x['mouse']][x['window'],x['condition']]=x
 block=defaultdict(list)
 for (reg,sub,m),b in d.items():
    for k in ('dp','dc','auc','p','blank'):
        for (window,c),x in b.items():
            val=x[k]-(.5 if k=='auc' else 0)
            block[reg,sub,window,c,k].append(val)
            if window=='post' and ('pre',c) in b:
                block[reg,sub,'post_minus_pre',c,k].append(x[k]-b['pre',c][k])
            if c=='strong' and (window,'weak') in b:
                block[reg,sub,window,'strong_minus_weak',k].append(x[k]-b[window,'weak'][k])
 return [dict(area=r,subset=s,window=w,condition=c,metric=k,**summary(x))for (r,s,w,c,k),x in block.items()]
if __name__=='__main__':
 p=Path(sys.argv[1]);a=pairs(read(p/'weak.tsv'));dump(p/'weak_mouse.tsv',a);dump(p/'weak_summary.tsv',sums(a))
