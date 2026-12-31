"""Public mouse data extraction. Run serially. Store selected arrays locally only."""
import os,sys,json,csv,datetime
from remote import root,source
import h5py,numpy as np
from pathlib import Path
def stamp():return datetime.datetime.now(datetime.timezone.utc).isoformat(timespec='seconds')
def fetch(row):
 dst=root/(row['file']+'.npz')
 if dst.exists():return
 with source(row['file']) as r,h5py.File(r,'r') as f:
    assert str(int(f['identifier'][()]))==row['session']
    k,=[i for i in f['intervals'] if 'Natural_Images' in i]
    g=f['intervals'][k]
    arrays={i:g[i][:] for i in ('start_time','stop_time','active','duration','flashes_since_change','omitted','is_change','stimulus_block','trials_id')}
    arrays['names']=g['image_name'].asstr()[:].astype('U')
    print(stamp(),row['file'],[(i,x.dtype.str,x.shape,x[:1])for i,x in arrays.items()],flush=True)
    u=f['units'];ids=u['id'][:].tolist();j=np.r_[0,u['spike_times_index'][:]].astype('int64')
    assert j[-1]==len(u['spike_times'])
    for reg in ('VISp','CA1'):
        for i,k in enumerate(row[reg+'_used'].split(',')):
            t=ids.index(int(k));s=u['spike_times'][j[t]:j[t+1]]
            assert len(s) and np.isfinite(s).all() and (np.diff(s)>=0).all()
            arrays[reg+str(i)]=s
    print(stamp(),row['file'],'success',r.used,flush=True)
    arrays.update(size=r.used,src=r.expected)
    assert all(not x.dtype.hasobject for x in arrays.values() if isinstance(x,np.ndarray))
    tmp=dst.with_suffix('.tmp.npz');np.savez(tmp,**arrays);tmp.replace(dst)
def roster():
 with open(Path(__file__).with_name('roster.tsv')) as f:return list(csv.DictReader(f,delimiter='\t'))
if __name__=='__main__':
 for row in roster():
    if (str(row['file']) in sys.argv[1:] or ('first' in sys.argv and row['first']=='1') or ('second' in sys.argv and row['first']=='0' and row['eligible']=='1')):
        try:fetch(row)
        except Exception as e:
            import traceback
            print(stamp(),row['file'],'error',str(e)[:200],flush=True);traceback.print_exc()
