"""Static geometric falsifiers. Angular sensitivity without any structural refinement or affinity claim."""
from access import *
def run(d):
    rows=[];ident=[];patch=[];angular=[]
    for key,label in configs.items():
        path=d/(key+'.cif.gz')
        res,ent,atom,inds,num=parse(path,key)
        if not inds:continue
        i=inds[0];target=atom[i]
        p=np.array([t[10:13]for t in atom],float)
        r=np.array([dict(C=1.70,N=1.55,O=1.52,S=1.80)[t[2]]for t in atom])
        same=np.array([t[6]==target[6]for t in atom])
        pos=np.array([int(t[8])if a else -1 for a,t in zip(same,atom)])
        delta=p-p[i];ds=np.linalg.norm(delta,axis=1)
        z=np.argmin(np.where(same,np.inf,ds))
        match=next((x.split()[2:4]for x in gzip.open(path,'rt')if x.split()[:2]==[atom[z][7],'UNP']),['-','-'])
        ident.append([key,label,*match,atom[z][5],atom[z][8],atom[z][3],ds[z]])
        j=[m for m,x in enumerate(pos)if x==335]
        ca,cb=[next(k for k in j if atom[k][3]==a)for a in ('CA','CB')]
        axis=p[cb]-p[ca];axis/=np.linalg.norm(axis);v=p[i]-p[cb]
        pts=sphere(8192)
        for radius in (1.4,2.,3.):
            for m in np.flatnonzero(same&(ds<6.0)):
                loc=p-p[m];near=np.sum(loc**2,axis=1)<124.
                a=exposed(same[near],loc[near],r[near],radius,pts)
                b=exposed(np.ones(sum(near),bool),loc[near],r[near],radius,pts)
                patch.append([key,label,radius,atom[m][5],pos[m],atom[m][3],ds[m],a,b])
            for deg in range(-180,180,5):
                th=np.deg2rad(deg)
                new=p[cb]+v*np.cos(th)+np.cross(axis,v)*np.sin(th)+axis*np.dot(axis,v)*(1-np.cos(th))
                dd=p-new
                dist=np.linalg.norm(dd,axis=1)
                # Omit atoms in the same residue only from the gross-clash screen
                bound=np.min(dist[pos!=335]/(1.8+r[pos!=335]))
                near=(dist<=12)&(np.arange(len(p))!=i)
                use=np.ones(sum(near),bool)
                a=exposed(same[near],dd[near],r[near],radius,pts)
                b=exposed(use,dd[near],r[near],radius,pts)
                angular.append([key,label,radius,deg,bound,a,b])
        for rad in (1.4,2.,3.):
            x=[u for u in patch if u[0]==key and u[2]==rad]
            for filt in (.78,.85):
                h=[m for m in angular if m[0]==key and m[2]==rad and m[4]>=filt]
                base=next(m for m in angular if m[0]==key and m[2]==rad and m[3]==0)
                rows.append([key,label,rad,filt,base[4],base[-1],len(h),sum(v[-1]>0 for v in h),max([m[-1] for m in h],default=None),sum(m[-2] for m in x),sum(m[-1] for m in x),sum(m[-1]for m in x if m[4]==335)])
        print(key,flush=True)
    write('d1_neighbors','pdb context entry uniprot residue label_pos atom distance_A',ident)
    write('d1_sensitivity','pdb context probe_A clash_screen original_min_ratio sulfur_A2 allowed nonzero max_A2 local_alone_A2 local_complex_A2 entire_335_A2',rows)
    write('d1_patch','pdb context probe_A residue label_pos atom center_A alone_A2 complex_A2',patch)
if __name__=='__main__':run(Path(sys.argv[1]))
