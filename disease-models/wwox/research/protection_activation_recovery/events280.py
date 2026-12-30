"""Reconstruct paired current-clamp stimulus opportunities. Mouse only.
Run from root with r2.1 cache as sole argument. Intermediate mouse-only
array stays beside the public source locally. Never redistribute raw data.
"""
import sys,time
from pathlib import Path
import numpy as np
from synapse279 import SOURCE,FIELDS,group,connect
HASH='dbf19786f9e0d0d73c26351dc29d69ef8c10a2e67e32e19ac73034a5624d48c5'
PAIRS='select '+FIELDS+''',p.pre_cell_id as driver,p.post_cell_id as target,
 a.electrode_id as srcel,b.electrode_id as dstel,d.pulse_amp_90th_percentile,d.noise_std'''+SOURCE+'order by p.id'
# The opportunity unit is a stimulus in the driver with the target recorded in
# current clamp in the same sweep. Left joins keep opportunities without a fit.
SQL='''select dst.id,sp.id,sp.pulse_number,sp.onset_time,sp.n_spikes,sp.first_spike_time,sp.qc_pass,
 mp.induction_frequency,mp.recovery_delay,pc.baseline_potential,pc.qc_pass,
 pr.id,pr.ex_qc_pass,pr.in_qc_pass,pf.dec_fit_reconv_amp,pf.baseline_dec_fit_reconv_amp,
 pf.dec_fit_latency,pf.dec_fit_nrmse,sp.previous_pulse_dt,src.id,pc.baseline_noise_stdev
 from recording src indexed by ix_recording_electrode_id
 cross join stim_pulse sp on src.id=sp.recording_id
 cross join recording dst indexed by ix_recording_sync_rec_id on dst.sync_rec_id=src.sync_rec_id
 cross join patch_clamp_recording pc on dst.id=pc.recording_id and pc.clamp_mode='ic'
 cross join multi_patch_probe mp on pc.id=mp.patch_clamp_recording_id
 left join pulse_response pr indexed by ix_pulse_response_stim_pulse_id
    on pr.stim_pulse_id=sp.id and pr.pair_id=? and pr.recording_id=dst.id
 left join pulse_response_fit pf on pf.pulse_response_id=pr.id
 where src.electrode_id=? and dst.electrode_id=?'''
VARS='rec stim k onset ns time sq freq gap v rq pr eq iq amp noise delay err prev src sd'.split()
def events(db,a):
    rows=list(db.execute(SQL,[a[x]for x in ['pair_id','srcel','dstel']]))
    return np.array([tuple(row) for row in rows],dtype=float).reshape(-1,len(VARS))
def run(q):
    db=connect(q,'medium',HASH)
    pairs=list(db.execute(PAIRS))
    assert len(pairs)==len(set(a['pair_id'] for a in pairs))==2800
    start=time.time()
    data={}; total=0
    for i,a in enumerate(pairs):
        z=events(db,a)
        data[str(a['pair_id'])]=z
        total+=len(z)
        if i%100==0:print(i,total,int(time.time()-start),flush=True)
    data['hash']=np.array(HASH)
    np.savez_compressed(q/'events280.npz',**data)
    print(total,int(time.time()-start))
if __name__=='__main__':run(Path(sys.argv[1]))
