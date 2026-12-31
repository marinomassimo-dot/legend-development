"""Re-audit the 2022 companion workbooks and labelled fits. No extrapolation to tissue."""
from tools_vt import Path,sha,write,sys
from slice_check import read
from itertools import combinations
import numpy as np
from math import atan,sqrt,cos,sin,pi,prod
def anova(n,m,s):
    n=np.asarray(n);m=np.asarray(m);s=np.asarray(s)
    a=len(n)-1;b=n.sum()-len(n)
    f=np.sum(n*(m-np.average(m,weights=n))**2)/a / (np.sum((n-1)*s*s)/b)
    # F via angular quadrature
    def integral(r):
        t=np.linspace(0,r,65537)[1:]-r/131072
        return float(r*np.mean(np.sin(t)**(b-1)*np.cos(t)**(a-1)))
    return [int(a),int(b),f,integral(atan(sqrt(b/a/f)))/integral(pi/2)]
def exact(a,b):
    v=np.r_[a,b]; n=len(a)
    def score(pick):
        return sum(float(v[i]<v[j])+.5*(v[i]==v[j]) for i in pick for j in range(len(v)) if j not in pick)
    d=lambda z:abs(z-len(a)*len(b)/2)
    u=score(range(n))
    w=[d(score(s))>=d(u) for s in combinations(range(len(v)),n)]
    return [float(u),sum(w),len(w),float(np.mean(w))]
def matrix(path,idx):
    return next(read(path,[idx]))[1]
def main(c):
    paths={i:c/f'kos{i}.xlsx' for i in (7,8,9,10,14,16,17,18)}
    write('source_2022','number bytes sha256 url',[(i,p.stat().st_size,sha(p),f'https://static-content.springer.com/esm/art%3A10.1038%2Fs41586-022-05472-9/MediaObjects/41586_2022_5472_MOESM{i}_ESM.xlsx') for i,p in paths.items()])
    def array(i,idx,col):
        a=matrix(paths[i],idx)
        return np.array([a[f'{col}{j}'] for j in range(2,len(a)+1)if isinstance(a.get(f'{col}{j}'),float)])
    quality=[]
    for code,i,j in [('on',2,4),('off',3,5)]:
        a=array(7,i,'A');b=array(10,j,'A')
        quality.append([code,len(a),len(b),sum(a==b),a.mean(),np.median(a),min(a),max(a),sum(a%2==0),sum(a%3==0)])
    write('overlap','dwell hybrid_count intact_count equal_ordered mean_s median_s min_s max_s div2 div3',quality)
    z=matrix(paths[8],4)
    chloride=[]
    for letter,sup,ref in [('B','plus',8),('C','minus',5)]:
        on,off=[z[letter+str(k)]for k in (2,3)]
        chloride.append([letter,z[letter+'1'],sup,on,off,on/(on+off)])
    write('chloride','column workbook_label figure_assignment on_s off_s on_share_proxy',chloride)
    a,b=[array(16,1,x) for x in 'AB']
    write('chloride_control','no_cl_n with_cl_n no_cl_mean with_cl_mean no_cl_median with_cl_median u_lt tail allocations exact',[[len(a),len(b),a.mean(),b.mean(),np.median(a),np.median(b),*exact(a,b)]])
    amp,active,adp=[matrix(paths[9],i)for i in [3,4,5]]
    # Supplementary Fig 6 panels b and c visually transcribed. Fit errors as printed.
    times=[(246,31,237,43),(139,12,189,31),(335,31,312,32),(174,9,122,6)]
    series=[]
    for i,k in enumerate('BCDE'):
        on,u,off,v=times[i]
        series.append([int(amp[k+'1']),[5,4,9,9][i],amp[k+'2'],amp[k+'3'],[7,4,4,8][i],active[k+'2'],active[k+'3'],on,u,off,v,on/(on+off),1/off])
    write('atp','ATP_uM n_amplitude plateau sd_amplitude n_active active_pct sd_active on_s on_fit_error off_s off_fit_error fitted_share off_exit_per_s',series)
    rows=[]
    for name,i in [('plateau',1),('occupancy',4)]:
        for start in [0,1]:
            n,m,s=[np.array([a[j]for a in series[start:]])for j in [i,i+1,i+2]]
            rows.append([name,len(n),sum(n),*anova(n,m,s)])
    write('atp_tests','outcome levels total_n df1 df2 F one_way_tail',rows)
    rows=[]
    for k,out in [(3,'plateau'),(5,'occupancy')]:
        a,b=[np.array([adp[c+str(i)]for c in 'CDEFG'])for i in [k,k+1]]
        rows.append([out,a.mean(),b.mean(),np.median(a),np.median(b),sum(b<a),*exact(a,b)])
    write('adp','outcome mean_before mean_after median_before median_after lower_by_column u_lt tail allocations exact',rows)
    t=array(10,2,'A')
    write('first','n first_s median_s last_s on_grid_3s count_by100s count_by120s count_by160s',[[len(t),min(t),np.median(t),max(t),sum(t%3==t[0]%3),sum(t<=100),sum(t<=120),sum(t<=160)]])
if __name__=='__main__':main(Path(sys.argv[1]))
