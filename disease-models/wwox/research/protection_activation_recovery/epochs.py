"""Cache short epoch arrays locally from the selected public DANDI mouse recordings.
Only aggregate results should be shared. Claar et al., CC BY 4.0, DANDI 000458.
"""
from pathlib import Path
import h5py
import hashlib
import numpy as np
import sys


def inputs(cache):
    for line in Path(__file__).with_suffix('.sha256').read_text().splitlines():
        digest,name=line.split()
        yield digest,cache/name


def extract(path,dst):
    with h5py.File(path,'r') as f:
        assert 'units' not in f
        trial=f['intervals/trials']
        assert set(trial['stimulus_type'][:])=={b'electrical'}
        start=trial['start_time'][:]
        assert np.min(np.diff(start))>1.8
        current=trial['estim_current'][:].astype(int)
        state=trial['behavioral_epoch'][:].astype(str)
        valid=trial['is_valid'][:].astype(bool)
        running=trial['is_running'][:].astype(bool)
        dep=np.unique(trial['estim_target_depth'][:].astype(str))
        assert len(dep)==1
        e=f['acquisition/ElectricalSeriesEEG']
        electrodes=f['general/extracellular_ephys/electrodes']
        use=electrodes['is_data_valid'][:][e['electrodes'][:]].astype(bool)
        data=e['data']
        ts=e['timestamps'][:]
        assert (np.diff(ts)>0).all()
        nearest=np.searchsorted(ts,start)
        assert nearest.min()>1500 and nearest.max()<len(ts)-1500
        nearest-=((ts[nearest]-start)>(start-ts[nearest-1])).astype(int)
        # 2.5 kHz source. Bin five consecutive observations to 2 ms.
        indices=nearest[:,None]+np.arange(-1250,1250)[None,:]
        err=np.abs(ts[indices]-start[:,None]-np.arange(-1250,1250)[None,:]/2500).max(1)
        valid&=err<.0005
        assert valid.sum()>0
        ep=np.empty((len(start),use.sum(),500),dtype='float32')
        for col,j in enumerate(np.flatnonzero(use)):
            y=data[:,j][indices]
            ep[:,col,:]=y.reshape(len(y),-1,5).mean(-1)*float(data.attrs['conversion'])*1e6
        b=f['processing/behavior/BehavioralTimeSeries/running_speed']
        t0=float(b['starting_time'][()])
        rate=float(b['starting_time'].attrs['rate'])
        speed=b['data'][:].ravel()
        read=lambda s:speed[max(0,int(np.ceil((s-.5-t0)*rate))):int(np.ceil((s-t0)*rate))]
        pre=np.array([np.nanmean(read(s)) if len(read(s)) else np.nan for s in start])
        np.savez(dst,ep=ep,condition=state,current=current,valid=valid,running=running,
                 pre=pre,depth=dep[0],start=start)


def run(cache):
    for digest,path in inputs(cache):
        dst=path.with_suffix('.npz')
        if dst.exists():continue
        with path.open('rb') as f:
            assert hashlib.file_digest(f,'sha256').hexdigest()==digest
        extract(path,dst)
        print('Extracted',flush=True)


if __name__=='__main__':
    run(Path(sys.argv[1]))
