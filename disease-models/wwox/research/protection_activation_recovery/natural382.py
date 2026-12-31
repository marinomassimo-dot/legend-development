"""Unaltered spike vectors. From public382.md run natural382.py SCRATCH OUT after decode382.py."""
from decode382 import *
from collections import defaultdict

def align(m,y,n,fold,restrict):
    z=[]
    for key in np.unique(y):
        left,right=np.nonzero(y==key)[0],np.nonzero(y==key)[0]
        u,v=np.where(n[left,0,None]==n[right,1])
        pairs=[(abs(m[a,0]-m[b,1]),int(a),int(b)) for a,b in zip(left[u],right[v])
               if not restrict or fold[m[a,0]]==fold[m[b,1]]]
        l=set();r=set()
        for dist,a,b in sorted(pairs):
            if a in l or b in r:continue
            l.add(a);r.add(b)
            z.append([m[a,0],m[b,1]])
    return np.asarray(z,int).reshape(-1,2)

def runset(q,out):
 sessions,_=pop(q)
 ref={}
 for row in csv.DictReader(open(out/'decode382.tsv'),delimiter='\t'):
    if row['signal']=='count' and row['window']=='3' and row['pos']=='1':
        ref[int(row['mouse']),row['block']]=[int(row[k]) for k in ('trials','ref_correct','gap_correct','gain','loss')]
 lines=[]
 for i,s in enumerate(sorted(sessions),1):
    with np.load(q/f'{s}.npz')as f:d=dict(f)
    a,p,m,_,_=pairs(d)
    image=d['image_name'][a];miss=d['omitted'][a]==1
    y=np.full(len(image),-1)
    y[~miss]=np.unique(image[~miss],return_inverse=True)[1]
    good=(~miss)&(d['is_change'][a]==0)
    for k in [-2,-1,1,2]:good&=np.roll(image,k)==image
    good[:5]=good[-5:]=False
    for pos in [-1,0,1,2]:good[m.ravel()+pos]=False
    fold=np.arange(len(a))*5//len(a)
    for tag,ix in zip(('active','replay'),(a,p)):
        mat=d['counts'][:,ix,3].T.astype(float)
        n=mat[m+1].sum(-1)
        sets={'full':m}
        for h in range(3):sets['within'+str(h)]=m[abs(n[:,0]-n[:,1])<=h]
        for how in ('time','across'):
            sets[how]=align(m,y[m[:,0]],n,fold,how=='time')
        for label,mm in sets.items():
            assert all(len(np.unique(col))==len(mm) for col in mm.T)
            target=y[mm[:,0]+1];assert np.array_equal(target,y[mm[:,1]+1])
            pred=np.full((len(mm),2),-1)
            codes=np.sort(fold[mm],axis=1)
            for block in np.unique(codes,axis=0):
                test=np.all(codes==block,axis=1)
                use=good&(np.convolve((~np.isin(fold,block)).astype(int),np.ones(11,int),'same')==11)
                assert not use[mm[test]+1].any() and np.min(np.bincount(y[use],minlength=8))>=5
                pred[test]=decode(mat,y,use,mm[test]+1,'count')
            assert np.all(pred>=0)
            hit=pred==target[:,None]
            gain=np.sum(hit[:,1]&~hit[:,0]);loss=np.sum(hit[:,0]&~hit[:,1])
            vec=[len(mm),*hit.sum(0),gain,loss]
            if label=='full':assert vec==ref[i,tag]
            size=mat[mm+1].sum(-1)
            if label in ('time','across','within0'):assert np.all(size[:,0]==size[:,1])
            lines.append([i,tag,label,*vec,int(np.sum(size.sum(-1)==0)),*map(int,size.sum(0))])
 with (out/'natural382.tsv').open('w')as f:
    w=csv.writer(f,delimiter='\t',lineterminator='\n');w.writerow('mouse block subset n ref gap gain loss both_zero ref_spikes gap_spikes'.split());w.writerows(lines)
 with (out/'support382.tsv').open('w')as f:
    w=csv.writer(f,delimiter='\t',lineterminator='\n');w.writerow('block subset mice n gain loss both_zero pooled mouse_mean lo hi'.split())
    for tag in ('active','replay'):
        for label in sets:
            v=np.array([r[3:]for r in lines if r[1:3]==[tag,label] and r[3]>0])
            total=v.sum(0)
            assert np.all((v[:,2]-v[:,1])==(v[:,3]-v[:,4]))
            z=(v[:,2]-v[:,1])/v[:,0]
            boots=np.random.default_rng(382130).choice(z,(20000,len(z)),replace=True).mean(1)
            w.writerow([tag,label,len(v),total[0],*total[3:6],*np.round([(total[2]-total[1])/total[0],z.mean(),*np.quantile(boots,[.025,.975])],6)])
if __name__=='__main__':runset(*map(Path,sys.argv[1:]))
