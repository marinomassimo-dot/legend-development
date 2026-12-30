"""Re-use the joint gain and preservation test with signal-calibrated conductances."""
import sys
import csv
from pathlib import Path
import numpy as np
from synphys import write
import duration_summary as ds


def main(folder):
    old=ds.read(folder/'duration_main.tsv',288)[:96]
    # Check all voltages used in the independent inverse fit.
    text=Path(__file__).with_name('rebuilt.cpp').read_text()
    with Path(__file__).with_name('scaling_positions.tsv').open() as f:
        rows=[r for r in csv.DictReader(f,delimiter='\t') if r['family']=='coarse' and r['short_ms']==r['gap']=='250' and r['measure'] in ('primary','ordinary')]
    assert len(rows)==8
    for r in rows:
        for v in ('early','return'):assert ('%.6f'%float(r[v]))[1:] in text
    table=[];paired=[]
    arms=['none','base','a','aLong','aLoad','b','bLong','bLoad','fixed','both']
    for typ,tag in enumerate(('primary','ordinary')):
        a=np.genfromtxt(folder/f'rebuilt_{typ}.tsv',names=True,dtype=None,encoding='utf-8').reshape(96,2,2,3,10)
        assert np.all(a['arm']==arms) and (a['n']==8192).all()
        assert np.all(a['id'][:,0,0,0,0]==old['id'][:,0,0,0,0])
        assert np.all(a['probe']==np.array([1,4])[:,None,None,None])
        assert np.all(a['drive']==np.arange(2)[:,None,None]) and np.all(a['contacts']==np.array([1,4,12])[:,None])
        for k in ('any','by15','pre'):
            assert np.allclose(a[k][...,0],old[k][:,:,0,:,0,None],atol=1.e-7)
        assert np.allclose(a['pre']+a['by15'],a['any'],atol=1.2e-8)
        weak=a['any'][:,:,0]
        v=weak[:,:,:,0,None]-weak
        h=a['by15'][:,:,1]
        elig=(v[...,1]>=.10)&(h[...,1]>=.80)
        for x,y in [('a','aLong'),('a','aLoad'),('b','bLong'),('b','bLoad'),('b','fixed'),('b','both'),('fixed','both'),('bLong','both')]:
            ix,iy=arms.index(x),arms.index(y)
            lost=v[...,ix]<=v[...,1]-.1
            added=v[...,iy]-v[...,ix]
            ok=(h[...,iy]>=.80)&(h[...,iy]>=h[...,1]-.05)&(h[...,iy]>=h[...,ix]-.05)
            gain=added>=.05
            full=gain&ok&lost&(v[...,iy]>=v[...,1]-.05)
            for s,contacts in enumerate((1,4,12)):
                both=elig[:,:,s].all(axis=1)
                benefit=gain[:,:,s]&ok[:,:,s]&both[:,None]
                success=full[:,:,s]&both[:,None]
                paired.append([tag,x,y,contacts,int(sum(both)),int(sum(benefit[:,0])),int(sum(benefit[:,1])),int(sum(benefit.all(1))),int(sum(success.all(1)))])
                for j,probe in enumerate((1,4)):
                    def count(k):return int(sum((k&elig)[:,j,s]))
                    table.append([tag,x,y,contacts,probe,len(a),count(elig),count(lost),count(gain),count(gain&~ok),
                                  count(gain&ok),count(full),count(added<=-.05),
                                  float(np.median(added[:,j,s])),float(np.median(h[:,j,s,iy]-h[:,j,s,ix]))])
    write('rebuilt_positions','shape from to convergence probe total eligible deficit gain guard_failed useful recovered worse median_change_all median_signal_all',table)
    write('rebuilt_common','shape from to convergence common useful_first useful_fourth useful_both recovered_both',paired)


if __name__=='__main__':main(Path(sys.argv[1]))
