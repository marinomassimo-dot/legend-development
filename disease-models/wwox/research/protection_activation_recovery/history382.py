"""Reconcile binary and total counts in matched event pairs. No raw export.
Public scratch as vb_read382.py. Input: SCRATCH OUT."""
from vb_read382 import *
def compute(q,out):
 sessions,_=pop(q)
 results=[]
 for i,s in enumerate(sorted(sessions),1):
    with np.load(q/f'{s}.npz') as f:d=dict(f)
    a,p,m,_,_=pairs(d)
    img,om=m.T
    z=d['counts'].astype(np.int32)
    assert np.array_equal(d['win'][:4]*1000,[[-240,-160],[-80,0],[0,40],[40,120]])
    for tag,ix in [('active',a),('replay',p)]:
        for pos in (-1,0,1,2):
            u,v=z[:,ix[img+pos]],z[:,ix[om+pos]]
            equal0=u[:,:,1]==v[:,:,1]
            equal1=u[:,:,0]==v[:,:,0]
            for scope,take in [('all',np.ones_like(equal0)),('equal80',equal0),('equal2',equal0&equal1),('silent2',equal0&equal1&(u[:,:,1]==0)&(u[:,:,0]==0))]:
                # Matched within the same unit, flank and block. Do not equate history prior to the gap.
                for j in [3,4,5]:
                    x=u[:,:,j][take];y=v[:,:,j][take]
                    def measure(x):
                        return [int((x>0).sum()),int(x.sum()),int(np.maximum(0,x-1).sum()),int((x>=2).sum())]
                    gain=np.sum((y>0)&(x==0));loss=np.sum((x>0)&(y==0))
                    results.append([i,tag,pos,scope,int(d['win'][j,0]*1000),len(x),int(take.any(axis=1).sum()),*measure(x),*measure(y),gain,loss,int(np.sum((y>0)&(x>0))),int((y-x)[(y>0)&(x>0)].sum())])
 with (out/'history382.tsv').open('w')as f:
    w=csv.writer(f,delimiter='\t',lineterminator='\n');w.writerow('mouse block pos scope start n units ref_hit ref_count ref_extra ref_multi omit_hit omit_count omit_extra omit_multi gain loss joint joint_delta'.split());w.writerows(results)
def compare(out):
 from collections import defaultdict
 d=defaultdict(list)
 for r in csv.DictReader(open(out/'history382.tsv'),delimiter='\t'):
    x=lambda k:int(r[k])
    assert x('gain')-x('loss')==x('omit_hit')-x('ref_hit')
    if x('n')==0:continue
    values=[(x('omit_'+key)-x('ref_'+key))/x('n') for key in ['hit','count','extra','multi']]
    assert abs(values[0]+values[2]-values[1])<1e-10
    d[r['block'],r['pos'],r['scope'],r['start']].append([x('n'),x('units'),*values,x('gain')/x('n'),x('loss')/x('n'),x('joint_delta')/x('n')])
 with (out/'paired382.tsv').open('w')as f:
    w=csv.writer(f,delimiter='\t',lineterminator='\n');w.writerow('block pos scope start mice n units hit count extra multi gain loss joint_delta hit_positive count_positive extra_positive'.split())
    for k,data in d.items():
        a=np.array(data);w.writerow([*k,len(a),*a[:,:2].sum(0).astype(int),*np.round(a[:,2:].mean(0),7),*(a[:,2:5]>0).sum(0)])
if __name__=='__main__':
    q,out=map(Path,sys.argv[1:]);compute(q,out);compare(out)
