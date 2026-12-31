"""Sensitivity to using the author mask and stable location. Never pool masks as replications."""
from weak import *
from mouse import pairs,sums
from collections import Counter
import hashlib
def run(src,out):
 log=json.loads((src/'archive.json').read_text());mice={};meta=[];data=[]
 for item in log['files']:
    i=item['i'];mouse=mice.setdefault(item['name'].split('_')[0],len(mice)+1)
    with np.load(src/f'file{i}.npz') as ff:z=dict(ff)
    mf=src/('mask'+str(i)+'.npy');w=np.load(mf,allow_pickle=False).ravel()
    code=z['clusters._phy_annotation']
    assert len(code)==len(w) and w.dtype==bool
    pc=z['clusters.peakChannel'].astype('i')-1
    loc=np.array([i.strip().split('\t')[-1] for i in z['channels.brainLocation'][1:]])
    stable=loc[pc]==np.append(loc,'X')[pc+1]
    onset,l,r,lev,good,base,weak,strong,blank=conditions(z)
    x=count(z,'trials.visualStim_times',(30,130))
    for label,region in [('VISp',np.isin(loc[pc],['VISp','VISp1','VISp2/3','VISp4','VISp5','VISp6a','VISp6b'])),('CA1',loc[pc]=='CA1')]:
        k=w&region;h=(code==2)&region
        meta.append(dict(file=i,mouse=mouse,region=label,manual=int(h.sum()),author=int(k.sum()),common=int((k&h).sum()),stable_author=int((k&stable).sum()),stable_manual=int((h&stable).sum()),sha256=hashlib.sha256(mf.read_bytes()).hexdigest()))
        for sub,mask in [('manual_stable',h&stable),('author',k),('author_stable',k&stable),('intersect',k&h),('manual13',h),('author13',k)]:
            if mask.sum()<(13 if sub.endswith('13')else 1):continue
            for cond,im in [('weak',weak),('strong',strong)]:
                c=im&base;b=base&blank
                if min(c.sum(),b.sum())<3:continue
                ans=compare(x[mask][:,c],x[mask][:,b])
                data.append(dict(file=i,mouse=mouse,area=label,subset=sub,condition=cond,window='post',n=int(mask.sum()),image=int(c.sum()),blank_trials=int(b.sum()),**{a:round(v,8) for a,v in ans.items()}))
 dump(out/'mask_coverage.tsv',meta);dump(out/'mask_mouse.tsv',pairs(data));dump(out/'mask_summary.tsv',sums(pairs(data)))
if __name__=='__main__':run(Path(sys.argv[1]),Path(sys.argv[2]))
