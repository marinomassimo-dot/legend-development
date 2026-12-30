"""Exploratory extension to potential alternate endophilins and uncoating in the same mosaic."""
from compare_guides import genes,np,Path,score,writer,load
import sys,hashlib
import inputs
from paired import source_means
d=Path(sys.argv[1])
extra='Sh3gl1 Sh3gl3 Dnajc6 Gak Hspa8 Itsn1 Syt2 Syt7 Ston2 Amph Dnm3 Dnm2 Clta Cltb Snap91'.split()
genes.extend(extra)
inputs.o.targets[:]=genes
data=load(d)
hashes=Path(__file__).with_name('coat.sha256')
got=''.join(hashlib.sha256((d/(g+'.bin')).read_bytes()).hexdigest()+'  '+g+'.bin\n' for g in extra)
if hashes.exists():assert got==hashes.read_text()
else:hashes.write_text(got)
w=writer('coat','region bands wt feature weight mice litters raw_W W N S ratio over_N over_S omit_low omit_high')
for region in ['CTX_PV','CTX_GABA','HIP_GABA','CTX_Glut','HIP_Glut']:
    for b in [3,5,10]:
        sub=data[-1][region]
        x=source_means(data,sub,b,genes)
        raw,_=source_means(data,sub,b,genes,True)
        lit=np.array([v[0] for v in x.values()])
        size=np.array([v[1] for v in x.values()])
        mat=np.stack([v[2] for v in x.values()])
        for mode,wt in [('litter',1/np.bincount(lit)[lit]),('size',size)]:
            v=np.stack([np.average(mat,axis=0,weights=wt*(lit!=j)) for j in [-1,*np.unique(lit)]])
            for g in ['Sh3gl2','Synj1','Cltc','Dnm1',*extra,'Sh3gl2+Sh3gl1']:
                idx=[genes.index(k) for k in g.split('+')]
                r=v[:,:,idx].sum(-1)
                if np.any(r[:,1:].mean(-1)<=0) or np.any(r[0,1:]<=0):continue
                s=score(r)
                w([region,b,mode,g,round(size.sum()),len(size),len(np.unique(lit)),raw[0,idx].sum(),*np.round([*r[0],s[0],*list(r[0,0]/r[0,1:]),s[1:].min(),s[1:].max()],6)])
