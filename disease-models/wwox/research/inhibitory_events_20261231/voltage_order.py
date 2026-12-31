"""One-second response versus flanking 250 ms controls and the converse, matched by route."""
from pathlib import Path
import numpy as np
from collections import defaultdict,Counter
from choices import rows
from ordinals import save
import sys
def measures(row):
    x={k:float(row[k]) for k in ('hold','minimum_rise','minimum_peak')}
    for tag in ('first','probe','eight'):
        for k in ['peak','rise','latency','response_0','ref']+(['response_40','response_80']if tag!='eight'else []):
            x[tag+'_'+k]=float(row[tag+'_'+k])
        for k in ['net','rawnet']:x[tag+'_'+k]=float(row[tag+'_'+k])
    for k in ('response_0','response_40','response_80','peak','rise','ref','latency','net','rawnet'):
        x['adj_'+k]=x['probe_'+k]-x['first_'+k]
    for tag in ('first','probe','adj'):
        x[tag+'_center']=x[tag+'_response_0']-(x[tag+'_response_40']+x[tag+'_response_80'])/2
    return x
def analyze(out):
    f={(x['A'],x['rec']):x for x in rows(out/'rec_self.tsv')}
    q=defaultdict(list);index={}
    for x in rows(out/'voltage.tsv'):
        ix=x['A'],x['rec'];g=f[ix]|x
        c,s,t=x['cls'],x['slice'],x['target']
        h=measures(g);labels=list(h)
        r=(float(x['t']),int(float(x['gap'])),x['rec'],np.array(list(h.values())))
        q[c,s,t,x['A'],x['pv']].append(r);index[ix]=r
    order=Counter()
    for x in rows(out/'voltage_pairs.tsv'):
        if x['cap']!='60':continue
        u,w=(index[x['pair'],x[k]] for k in ('long','short'))
        order[x['cls'],w[1],'later'if u[0]>w[0]else 'earlier']+=1
    save(out/'order_counts.tsv','cls reference long_position n',[[*k,n]for k,n in sorted(order.items())])
    details=[];stats=[];summary=[]
    for gap in (250,125):
        for center in (1000,gap):
            opposite=gap if center==1000 else 1000
            sign=1 if center==1000 else -1
            for key,seq in q.items():
                ref=sorted(v for v in seq if v[1]==opposite)
                for k,_,rec,obs in (v for v in seq if v[1]==center):
                    l=[v for v in ref if v[0]<k];r=[v for v in ref if v[0]>k]
                    if not l or not r:continue
                    a,b=l[-1],r[0]
                    da=k-a[0];db=b[0]-k
                    w=(da*b[3]+db*a[3])/(da+db)
                    diff=sign*(obs-w)
                    details.append([gap,center,*key,rec,a[2],b[2],da,db,*diff])
            for cls in ('ex','in'):
                for cap in (60,90,120,240):
                    for tag in ('all','pv'):
                        by=defaultdict(list)
                        for g,ce,c,s,t,p,pv,rec,l,r,da,db,*vals in details:
                            if c==cls and g==gap and ce==center and max(da,db)<=cap and (tag=='all' or pv=='1'):
                                by[s,t,p].append(vals)
                        cells=defaultdict(list);sl=defaultdict(list)
                        for (s,t,p),vals in by.items():cells[s,t].append(np.mean(vals,axis=0))
                        for (s,t),vals in cells.items():sl[s].append(np.mean(vals,axis=0))
                        head=[gap,center,cls,cap,tag]
                        support=[sum(map(len,by.values())),len(by),len(cells),len(sl)]
                        summary.append([*head,*support])
                        if not sl:continue
                        for term,v in zip(labels,np.array([np.mean(vals,axis=0) for vals in sl.values()]).T):
                            omit=[np.median(np.delete(v,i))for i in range(len(v))]if len(v)>1 else ['NA']
                            stats.append([*head,*support,term,np.median(v),np.mean(v),sum(v>0),min(omit),max(omit)])
    hdr='gap center cls cap tag opportunities routes cells slices'
    save(out/'clock_details.tsv','gap center cls slice target pair pv middle left right earlier_s later_s '+' '.join(labels),details)
    save(out/'clock_support.tsv',hdr,summary)
    save(out/'clock_stats.tsv',hdr+' term median mean positive omit_min omit_max',stats)
if __name__=='__main__':analyze(Path(sys.argv[1]))
