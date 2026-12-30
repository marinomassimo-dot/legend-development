"""Reconstruct pulse amplitudes from the public 2.1 medium release, no raw trajectories.
Usage python -B trials.py path/to/medium.sqlite path/to/local_cache.npz"""
import numpy as np
from pathlib import Path
import sys
from synphys import connect,folds,DELAYS
SQL="""
SELECT pr.recording_id, sp.pulse_number+1, f.dec_fit_reconv_amp, mp.recovery_delay,
       sp.n_spikes, f.baseline_dec_fit_reconv_amp, sp.id, ss.peak_value, ss.max_slope, pc.baseline_potential, tp.input_resistance, f.fit_amp, sp.onset_time, sp.first_spike_time, pc.baseline_noise_stdev, (prepc.clamp_mode='ic'), prepc.baseline_potential, prepc.qc_pass, pc.qc_pass
FROM pulse_response pr
JOIN pulse_response_fit f ON f.pulse_response_id=pr.id
JOIN stim_pulse sp ON sp.id=pr.stim_pulse_id
JOIN patch_clamp_recording pc ON pc.recording_id=pr.recording_id
JOIN patch_clamp_recording prepc ON prepc.recording_id=sp.recording_id
JOIN multi_patch_probe mp ON mp.patch_clamp_recording_id=pc.id
LEFT JOIN stim_spike ss ON ss.stim_pulse_id=sp.id AND sp.n_spikes=1
LEFT JOIN test_pulse tp ON tp.id=pc.nearest_test_pulse_id
WHERE pr.pair_id=? AND pc.clamp_mode='ic' AND mp.induction_frequency=50
 AND pr.{}_qc_pass=1 AND f.dec_fit_reconv_amp IS NOT NULL
ORDER BY pr.recording_id,sp.pulse_number
"""
def extract(path,out):
    with path.open('rb') as f:
        assert __import__('hashlib').file_digest(f,'sha256').hexdigest()=='dbf19786f9e0d0d73c26351dc29d69ef8c10a2e67e32e19ac73034a5624d48c5'
    c=connect(path)
    samples=[]; info=[]; animal={}
    for kind,aid,ok,r in folds(c):
        if not ok:continue
        pid,pre,post,_,age,_,_,_,_,pol,_,scale,details,expt,sl,pl,ql=r
        recs={}
        for rec,pulse,amp,delay,spikes,noise,stim,*extra in c.execute(SQL.format(pol),(pid,)):
            if delay is None:continue
            t=min(DELAYS,key=lambda v:abs(delay*1000-v))
            if abs(delay*1000-t)>5.00001 or not 1<=pulse<=12:continue
            a=recs.setdefault((rec,t,delay),np.full((12,16),np.nan))
            assert np.isnan(a[pulse-1,0])
            a[pulse-1]=[amp,spikes,noise,stim,*extra]
        for (rec,t,delay),a in recs.items():
            samples.append(a)
            info.append([pid,pre,post,animal.setdefault(aid,len(animal)),age,expt,sl,kind,scale,rec,t,pl,ql,delay])
    np.savez_compressed(out,samples=np.asarray(samples),info=np.array(info,dtype=str))
if __name__=='__main__':extract(Path(sys.argv[1]),Path(sys.argv[2]))
