"""Public matched cells. Conditional overlap distribution at fixed within-stratum margins. CACHE OUT."""
import math,csv
from screen360 import data, support, datasets, sys, np, Path
def joint(a,b):
    n=len(a)
    k=sum(a)
    j=sum(b)
    mass=np.array([math.comb(k,h)*math.comb(n-k,j-h)/math.comb(n,j)for h in range(min(k,j)+1)])
    assert abs(sum(mass)-1)<1e-8
    return mass

def main(cache,out):
    d=data(cache)
    mask=d['ctx']&d['pv']
    names=list(d['genes'])
    x=d['raw'][:,names.index('Kcnq5')]>0
    with (out/'same360.tsv').open('w',newline='')as f:
        write=csv.writer(f,delimiter='\t',lineterminator='\n').writerow
        write('bins arm marker n kcnq5_count marker_count both expected varying_blocks varying_cells q025 q975 lower_equal upper_equal'.split())
        for bins in (5,1,10):
            sets=support(mask,d['cat'],d['arm'],d['depth'],bins)
            for a,l in enumerate('WNS'):
                idx=np.concatenate([t[a] for t in sets])
                for gene in ['Ethe1','Mpst','Gpx1','Kcnj11','Abcc8','Kcnb1']:
                    y=d['raw'][:,names.index(gene)]>0
                    h=int(np.sum(y[idx]&x[idx]))
                    z=[1.]
                    s=n=0
                    for t in sets:
                        ix=t[a]
                        p=joint(x[ix],y[ix])
                        if sum(p>0)>1:s+=1;n+=len(ix)
                        z=np.convolve(z,p)
                    assert np.isclose(sum(z),1)and z[h]>0
                    write([bins,l,gene,len(idx),sum(x[idx]),sum(y[idx]),h,round(z @ np.arange(len(z)),6),s,n,
                           *np.searchsorted(np.cumsum(z),[.025,.975]),round(z[:h+1].sum(),6),round(z[h:].sum(),6)])
if __name__=='__main__':main(*map(Path,sys.argv[1:]))
