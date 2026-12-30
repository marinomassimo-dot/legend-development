"""Read figure geometry, never pair symbols across panels. No source pixels distributed."""
from tools_vt import *
import pymupdf,math
from statistics import mean
def run(path):
 assert sha(path)=='cfacbd2aaab9ff9f9e7b60059b02ad29b1cacf1b79667b8d261258e01d4bd040'
 doc=pymupdf.open(str(path))
 pg=doc[7]
 assert 'Fig. 5' in pg.get_text()
 v=pg.get_drawings()
 assert len(v)==346
 rows=[];obs={};cv={}
 # PDF one-indexed page 8. With zero-indexed paths identify baseline and last labeled tick, and the two SEM endpoints.
 for panel,ticks,limit,control,mut,x1,x2 in [('D',(128,133),25,203,162,112,164),('E',(35,39),1200,121,68,195,241),
                          ('G',(6,12),120,23,16,309,351),('H',(287,293),150,305,297,405,445),('I',(314,318),200,328,322,496,537)]:
    lo,hi=[v[k]['rect'].y0 for k in ticks];scale=limit/(lo-hi)
    y=[];z=[]
    for arm,j in [('control',control),('loss',mut)]:
        r=v[j]['rect']
        assert r.width==0 and r.height>0
        mu=(lo-(r.y0+r.y1)/2)*scale;se=r.height/2*scale
        marks=[]
        for a in v:
            c=a['color'];s=a['rect']
            if not(c and max(c)-min(c)>.12 and x1<s.x0<x2 and lo>s.y0>=hi-2 and 3<s.width<4 and abs(s.width-s.height)<.1):continue
            if (c[0]>c[1])==(arm=='loss'):marks.append((lo-(s.y0+s.y1)/2)*scale)
        y.append(mu);z.append(se/mu)
        rows.append([panel,arm,j,lo,hi,limit,mu,se,len(marks),mean(marks) if marks else None])
    obs[panel]=y[1]/y[0]
    cv[panel]=z
 write('g6_geometry','panel arm error_path bottom top max_label approx_center approx_sem visible_shapes visible_avg',rows)
 result=[]
 for n0,n1 in [(35,28),(36,28)]:
    # Illustrate assumption of paired n and reported SEM. Population covariance magnitude capped by
    # (n-1)*SEM_D*SEM_L. This is not a confidence interval or proof of attainable matching.
    b0=(n0-1)*cv['D'][0]*cv['E'][0]
    b1=(n1-1)*cv['D'][1]*cv['E'][1]
    p=obs['D']*obs['E']
    result.append([n0,n1,obs['D'],obs['E'],p,b0,b1,p*(1-b1)/(1+b0),p*(1+b1)/(1-b0)])
 write('g6_scale','assumed_control assumed_loss density_ratio length_ratio product relative_bound_ctrl relative_bound_loss outer_min outer_max',result)
 r,m=obs['G'],obs['H']
 # Illustrative homogeneous pools. G is fraction normalized to WT, H monomer relative to WT.
 th=(r*m-1)/(r*(m-1))
 write('g6_complex','fraction_ratio monomer_ratio total_boiled_ratio control_fraction_equal simulated_control_fraction simulated_complex_ratio',[
   [r,m,obs['I'],th,f,r*m*(1-f)/(1-r*f)] for f in (.2,.4,.6,.8)])
if __name__=='__main__':run(Path(sys.argv[1]))
