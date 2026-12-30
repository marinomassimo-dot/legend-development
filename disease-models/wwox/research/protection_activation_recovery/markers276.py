"""Public P47T repeated library-tag sensitivity. python3 markers276.py OUTPUT.
Exploratory post-outcome controls. Small numbers and no causal adjustment.
"""
from repeated216 import counts, REGIONS, tagsets, design, labels
from branch276 import save,A,B,np,Path,sys
from scipy.spatial import ConvexHull
from scipy.optimize import linprog
def run(out):
    names,data=counts();tags,shared=tagsets(names)
    rows=[]
    for group,participants,reg in [('forebrain',tags,REGIONS[:3]),('complete',shared,REGIONS)]:
        k=design(names,participants,reg)
        ko,male,w,active=labels(['CTX_'+t for t in participants])
        def pan(s):
            m=np.stack([data[g][k]for g in s.split()])
            assert np.min(m)>0,s
            return np.log2(m).mean(0)
        ratio=pan(A)-pan(B)
        for cfg,a,b,c,d in [
          ('primary','SYN1 SNAP25 SYT1 MAP2','DCX SOX11','SLC17A7 SLC17A6','GAD1 GAD2 SLC32A1'),
          ('no_vglut2','SYN1 SNAP25 SYT1 MAP2','DCX SOX11','SLC17A7','GAD1 GAD2 SLC32A1'),
          ('no_vgat','SYN1 SNAP25 SYT1 MAP2','DCX SOX11','SLC17A7 SLC17A6','GAD1 GAD2'),
          ('cortical','SYN1 SNAP25 SYT1 MAP2','DCX SOX11','SLC17A7','GAD1 GAD2'),
          ('alternate','RBFOX3 DLG4 SYP','DCX','SLC17A7','SLC32A1')]:
            x=pan(a)-pan(b);z=pan(c)-pan(d)
            for region,yy,xx,zz in zip([*reg,'tag_average'],[*ratio,ratio.mean(0)],[*x,x.mean(0)],[*z,z.mean(0)]):
                v=np.c_[xx,zz]
                inside=[]
                for flag in [~ko,ko]:
                    e=ConvexHull(v[flag]).equations
                    inside.append(np.all(v[~flag]@e[:,:-1].T+e[:,-1]<1e-10,axis=1).sum())
                # A point of overlap can exist without any observed point inside the other polygon.
                same=np.stack([~ko,ko,*((v*(1-2*ko)[:,None]).T)])
                q=linprog(np.zeros(len(ko)),A_eq=same,b_eq=[1,1,0,0],method='highs')
                assert q.status in (0,2)
                for method,terms in [('markers',v),('markers_sex',np.c_[v,male])]:
                    h=np.c_[np.ones(len(ko)),ko,terms]
                    betas=[];codes=[]
                    for omit in [-1]+list(range(len(ko))):
                        use=np.arange(len(ko))!=omit
                        co,_,rank,_=np.linalg.lstsq(h[use],yy[use],rcond=None)
                        if rank==h.shape[1]:betas.append(co[1]);codes.append(omit)
                    assert -1 in codes
                    resid=ko-h[:,[0,*range(2,h.shape[1])]]@np.linalg.lstsq(h[:,[0,*range(2,h.shape[1])]],ko,rcond=None)[0]
                    ctrl=~ko
                    raw=yy[ko].mean()-yy[ctrl].mean()
                    rows.append([group,len(ko),region,cfg,method,*inside,int(q.success),1-(resid@resid)/np.sum((ko-ko.mean())**2),2**raw,2**betas[0],len(betas)-1,2**min(betas[1:]),2**max(betas[1:])])
    save(out,'markers','tagset n region panel model mutants_in_controls controls_in_mutants hull_intersection r2_group raw estimated loo_n loo_lower loo_upper',rows)
if __name__=='__main__':run(Path(sys.argv[1]))
