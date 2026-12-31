"""Between-mouse summaries and direction-checked discrimination in the visual control archive."""
from ranks import *
def controls(path):
 d=read(path/'ranks.tsv')
 b=defaultdict(list)
 for r in d:
    first,reg,block,contrast=(r[j]for j in ('first','area','block','contrast'))
    for k in ('count','binary','naive','clock','clock_raw','minute','minute_raw'):
        if r[k]!='':b[first,reg,block,contrast,k].append(float(r[k])-.5)
 out=[dict(first=f,area=g,block=p,contrast=q,metric=k,**summary(x))for (f,g,p,q,k),x in b.items()]
 dump(path/'rank_summary.tsv',out)
def between(path):
 d=read(path/'trials.tsv');a=defaultdict(dict)
 for x in d:a[x['area'],x['block'],x['mouse'],x['first']][x['slot']]=int(x['hits'])/int(x['slots'])
 z=defaultdict(list);m=[]
 for (reg,block,mouse,first),x in a.items():
    if first!='1' or (reg,block,mouse,'0') not in a:continue
    for label in ('R-O','R-BR','O-BO','G-N','after_adj','R','O','G','N','PR','PO'):
        u=measures(x)[label];v=measures(a[reg,block,mouse,'0'])[label]
        z[reg,block,label].append((u,v))
 for (g,p,l),both in z.items():
    u,v=np.array(both).T
    m.append(dict(area=g,block=p,contrast=l,n=len(u),positive_first=int((u>1e-10).sum()),positive_second=int((v>1e-10).sum()),positive_both=int(((u>1e-10)&(v>1e-10)).sum()),negative_both=int(((u< -1e-10)&(v< -1e-10)).sum()),opposite=int((u*v< -1e-10).sum()),median_first=round(np.median(u),7),median_second=round(np.median(v),7)))
 dump(path/'between.tsv',m)
def drift(path):
 d=read(path/'trials.tsv');a=defaultdict(dict)
 for x in d:a[x['area'],x['mouse'],x['first'],x['block']][x['slot']]=int(x['hits'])/int(x['slots'])
 d=[]
 for (reg,m,first,b),x in a.items():
    if b!='active':continue
    v=measures(x);w=measures(a[reg,m,first,'replay'])
    delta={k:round(v[k]-w[k],8) for k in v}
    d.append(dict(area=reg,mouse=m,first=first,**delta))
 dump(path/'paired_change.tsv',d)
if __name__=='__main__':
 p=Path(sys.argv[1]);controls(p);between(p);drift(p)
