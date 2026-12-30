"""Public Allen mouse events and clock cache only. Run coincide297.py CACHE OUT."""
import sys
import numpy as np
from pathlib import Path
from collections import defaultdict,Counter
from interval296 import data,match,clock,dump,LABELS

def difference(a,b):
    # ninth, following mean, 10, 11, 12, and two baseline-fit subtracted contrasts.
    u=b-a
    return np.column_stack((u[:,2],u[:,3],u[:,7:10],u[:,2:4]-u[:,12:14],u[:,2]-u[:,0],u[:,3]-u[:,1]))

def selections(z):
    (x,tx,_),(y,ty,_)=z[250],z[4000]
    if min(len(x),len(y))>=3:
        yield 'three',difference(x.mean(0)[None,:],y.mean(0)[None,:])[0],None
    if min(len(x),len(y))<2:return
    for m in ['strict','time','wide']:
        i,j,dt=match(x,y,tx,ty,m)
        if len(dt)<2:continue
        u=difference(x[i],y[j])
        yield m,u.mean(0),None
        if not ((dt>0).any()and(dt<0).any()):continue
        sides=np.array([u[dt>0].mean(0),u[dt<0].mean(0)])
        yield m+'_both',sides.mean(0),sides

def compare(sets,out):
    summary=[];overlap=[]
    for (m,lab),lst in sorted(sets.items()):
        values=np.array([row[1] for row in lst])
        orders=np.array([row[2] for row in lst]) if lst[0][2] is not None else None
        slices=len({a['slice_id'] for a,_,_ in lst})
        drivers=len({a['driver'] for a,_,_ in lst})
        for name,(i,j),threshold in [('raw',(0,1),0.),('raw_20uV',(0,1),.020),('raw_50uV',(0,1),.050),
                                      ('baseline_fit',(5,6),0.),('pre_gap',(7,8),0.)]:
            if orders is not None:
                order=(orders[:,:,[i,j]]>threshold).all(axis=(1,2))
                full=(orders[:,:,[0,2,3,4]]>threshold).all(axis=(1,2))if i==0 else None
            else:order=full=None
            good=np.isfinite(values[:,[i,j]]).all(1)
            u=values[good];k=len(u)
            if not k:continue
            plus=u[:,i]>threshold;late=u[:,j]>threshold
            even=(u[:,[0,2,3,4]]>threshold).all(axis=1)if i==0 else None
            summary.append([m,lab,name,len(lst),slices,drivers,k,sum(plus),sum(late),sum(plus&late),
                plus.sum()*late.sum()/k,sum(~plus&~late),sum(even)if even is not None else 'NA',
                sum(order[good])if order is not None else 'NA',sum(full[good])if full is not None else 'NA'])
        if lab not in ('pvalb_E','sst_E'):continue
        other=sets.get((m,'E_'+lab.split('_')[0]),[])
        def bundle(lis,inv):
            idx=defaultdict(list);sl=set();rev=set()
            for a,x,_ in lis:
                d,r=a['driver'],a['target']
                if inv:d,r=r,d
                idx[d].append(x[:2]);sl.add(a['slice_id']);rev.add((d,r))
            return idx,sl,rev
        first,sl1,ab=bundle(lst,False);second,sl2,ba=bundle(other,True)
        common=first.keys()&second.keys()
        tall=np.zeros(4,int)
        for k in common:
            a,b=[(np.mean(y[k],axis=0)>0).all() for y in (first,second)]
            tall+=np.array([a,b,a and b,not(a or b)])
        overlap.append([m,lab,len(lst),len(other),len(sl1&sl2),len(first),len(second),len(common),len(ab&ba),*tall])
    dump(out/'coincide297.tsv','design path comparison pairs slices drivers usable ninth following both reference neither all4 both_orders all4_orders',summary)
    dump(out/'common297.tsv','design output out_pairs in_pairs shared_slices out_drivers in_receivers shared_cells reciprocal out_both in_both both_sides neither_side',overlap)

def main(q,out):
    sets=defaultdict(list)
    for a,z in data(q,clock(q)):
        if not a['main']:continue
        for m,v,w in selections(z):
            sets[m,a['label']].append((a,v,w))
    compare(sets,out)

if __name__=='__main__':main(Path(sys.argv[1]),Path(sys.argv[2]))
