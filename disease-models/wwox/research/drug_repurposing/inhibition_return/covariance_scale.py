"""Signal-to-noise sensitivity for the six shared input series. No fitted release model."""
import sys
import csv
from pathlib import Path
import numpy as np
from covary import read,write,coupled

def test(path):
    x,i,g,_,_,s=read(path)
    samples=coupled(x,i,s)
    with Path(__file__).with_name('covary.tsv').open() as f:
        row=next(row for row in csv.DictReader(f,delimiter='\t') if row['field']=='response' and row['slot']=='delta')
        cutoff,obs=float(row['shuffled_high']),float(row['mean_r'])
    rng=np.random.default_rng(4113)
    reps=20000
    rows=[]
    for scale in ('background','initial'):
        r={}
        for idx in samples:
            a=g['response'][idx,0]
            m=a.mean(0)
            b=g['noise'][idx,8]-g['noise'][idx,0]
            sigma=b.std(0,ddof=1) if scale=='background' else np.sqrt(2)*a.std(0,ddof=1)
            assert np.all(sigma>0)
            draw=rng.random((reps,len(idx),2))>=.61
            noise=rng.standard_normal(draw.shape)*sigma
            for share,event in [('shared',draw[:,:,:1]),('independent',draw)]:
                for multiple in (.5,1.,2.):
                    y=-event.astype(float)*m+multiple*noise
                    z=y-y.mean(1,keepdims=True)
                    z/=np.sqrt((z*z).sum(1,keepdims=True))
                    r.setdefault((share,multiple),[]).append((z[:,:,0]*z[:,:,1]).sum(1))
        for (share,multiple),v in r.items():
            vals=np.mean(v,axis=0)
            rows.append([scale,multiple,share,reps,np.median(vals),*np.quantile(vals,[.025,.975]),
                         (vals>cutoff).mean(),(vals<=obs).mean()])
    write('covariance_scale','noise multiply event draws median_r low high fraction_over_shuffle_high fraction_at_or_below_record',rows)

if __name__=='__main__':test(sys.argv[1])
