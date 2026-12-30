"""Public mouse references. Run last304.py ALLEN_CACHE OUT after cycle 303."""
from coincide297 import data,clock,selections
from region298 import vectors,combine,fetch,labels,dump
from pathlib import Path
import numpy as np
import sys
def tissue(out):
    records=[]
    for reg,codes in [('CTX',('298','302')),('CB',('294','295'))]:
        x,y=[fetch(out,n)for n in codes]
        for tag,h in [('one',x),('two',y),('combined',combine(x,y))]:
            keys=sorted(h);mut,male,w,q=labels(keys)
            for (g,k,f),v in vectors(h,keys):
                if g not in ('Nptn','Gabrg2'):continue
                for sex,take in [('M',male),('F',~male)]:
                    a=v[take&~mut];b=v[take&mut]
                    records.append([reg,tag,g,k,f,sex,len(a),len(b),a.mean(),b.mean(),b.mean()-a.mean()])
    dump(out/'bysex304.tsv','region block gene side measure sex wt p47 reference variant delta',records)
def physiology(q,out):
    d=[];counts=[];cross=[]
    for a,z in data(q,clock(q)):
        if not a['main']:continue
        for model,v,w in selections(z):
            if model=='strict_both':
                d.append((a['label'],a['slice_id'],a['driver'],v,w))
    for lab in sorted({i[0]for i in d}):
        rows=[i for i in d if i[0]==lab]
        v=np.stack([x[3]for x in rows]);o=np.stack([x[4]for x in rows])
        masks=[]
        for tag,(i,j)in [('raw',(0,1)),('base',(5,6)),('before',(7,8))]:
            masks.append((tag,(v[:,[i,j]]>0)&np.isfinite(v[:,[i,j]])))
        allok=np.logical_and.reduce([k for _,k in masks])
        agree=((o[:,:,[0,1]]>0).all(1))
        masks.extend([('all',allok),('all_orders',allok&agree),('all_20',allok&(v[:,[0,1]]>.02))])
        for tag,k in masks:
            a,b=k.T;both=k.all(1)
            counts.append([lab,tag,len(k),sum(a),sum(b),sum(both),sum(a&~b),sum(~a&b),sum(~a&~b),
                           len({r[1]for r,t in zip(rows,both)if t}),len({r[2]for r,t in zip(rows,both)if t})])
        for group,index in [('slice',1),('driver',2)]:
            keys=sorted(set(r[index]for r in rows))
            for tag,k in masks:
                first=[];late=[]
                for x in keys:
                    r=k[[p[index]==x for p in rows]]
                    first.append(r.all(1).mean())
                    late.append((~r[:,0]&r[:,1]).mean())
                cross.append([lab,group,tag,len(keys),np.mean(first),np.mean(late)])
        if lab=='pvalb_E':
            assert len(v)==25
            assert [sum(k.all(1))for _,k in masks[:3]]==[17,15,13]
    dump(out/'joint304.tsv','path criterion pairs first later both first_only later_only neither slices drivers',counts)
    dump(out/'equal304.tsv','path unit criterion groups both_mean late_only_mean',cross)
if __name__=='__main__':
    q,out=map(Path,sys.argv[1:]);tissue(out);physiology(q,out)
