"""Removing probes or allowing heterogeneous challenges. Means, not probabilistic bounds."""
import affine as af
from affine import read,save,grid,Path,sys,np,itertools
def interval(r,y,k,c,level,probe,relative=False):
    # q=probability ON, solve linear inequalities over q in [0,1].
    lo,hi=0.,1.;start=1-c
    for j,t in enumerate(r):
        if int(t['cls'])!=c or int(t['clock'])!=k:continue
        b=int(t['bin'])
        a=y[start,j,:2];h=y[1-start,j,:2]
        req=[]
        if b<8:
            if y[0,j,4]<.98:return
            req.append((a[0]-.10,h[0]-.10))
        if (probe and b in (9,12,13))or(c==0 and b in (6,7))or(c==1 and (b<8 or (b==8 and float(t['bg'])>0))):
            def value(v):
                s=1 if c==0 else -1
                den=v[0]if relative else (float(t['bg'])if b==8 else 1.)
                return s*(v[1]-level*den)
            req.append((value(a),value(h)))
        for v,w in req:
            if min(v,w)>=0:continue
            if max(v,w)<0:return
            if v<0:lo=max(lo,-v/(w-v))
            else:hi=min(hi,v/(v-w))
            if lo>hi:return
    return lo,hi
def run(tag):
    src={}
    for phase in (['original','mix'] if tag=='mix' else ['coat','both']):
        for i,k in enumerate(grid(phase)):
            if k[-1] in (0,1):src.setdefault(k[:-1],{})[k[-1]]=phase,i
    outs=[];q={}
    limits=[(.02,.005,0),(.02,0,0),(.01,.005,0),(.01,.01,0),(.005,.01,0),(.02,.02,0),(.005,.02,0),(.05,.01,1)]
    for key,files in src.items():
        r,x=af.decode(*files[1]);s,z=af.decode(*files[0]);y=np.stack([x,2*z-x])
        for c,k,probe in itertools.product((0,1),(0,1),(0,1)):
            for level,rel in set((v[c],v[-1])for v in limits):
                q[key,k,c,level,rel,probe]=interval(r,y,k,c,level,probe,rel)
    for lag in sorted(set(k[-1]for k in src)):
        a=[k for k in src if k[-1]==lag]
        for (u,v,rel),probe,rule in itertools.product(limits,[1,0],['identical','schedule','scheduleNoise','anyClock']):
            n=shared=0;ds=[];example=''
            for i,e,k,j in itertools.product(a,a,[0,1],[0,1]):
                if rule=='identical' and i!=e:continue
                if rule in ('identical','schedule') and i[3]!=e[3]:continue
                if rule!='anyClock' and k!=j:continue
                n+=1
                p=q[i,k,0,u,rel,probe];t=q[e,j,1,v,rel,probe]
                if p is None or t is None:continue
                d=max(0,p[0]-t[1],t[0]-p[1])
                if not ds or d<min(ds):example=f'{i}/{k} {e}/{j} {p} {t}'
                ds.append(d);shared+=int(d==0)
            outs.append(dict(lag=lag,requiredI=u,ceilingE=v,relative=rel,probe=probe,rule=rule,n=n,anyPair=len(ds),shared=shared,minGap=min(ds,default=None),example=example))
    save('margins_'+tag+'.tsv',outs)
if __name__=='__main__':
    af.work=Path(sys.argv[1]);af.trials,af.seed=map(int,sys.argv[2:4]);run(sys.argv[4])
