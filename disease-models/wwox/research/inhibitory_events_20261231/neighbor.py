"""Preserve stimulation order and all intervening commands for multiply innervated mouse targets."""
import os, sys, json, gzip, hashlib, time
from pathlib import Path
from collections import defaultdict, Counter
from synapse279 import connect
dirn=Path(os.environ['A'])/'neighbor'
def inventory():
    small=connect(Path(os.environ['SYNDB']))
    q="""select e.ext_id,sl.id,p.id,c.cre_type,c.cell_class_nonsynaptic,po.cell_class_nonsynaptic,p.post_cell_id,sy.synapse_type,p.n_in_test_spikes,p.has_synapse,p.has_electrical,p.has_polysynapse,d.device_id,h.device_id,p.pre_cell_id,e.id from pair p join cell c on c.id=p.pre_cell_id join cell po on po.id=p.post_cell_id join electrode d on d.id=c.electrode_id join electrode h on h.id=po.electrode_id join experiment e on p.experiment_id=e.id join slice sl on sl.id=e.slice_id left join synapse sy on p.id=sy.pair_id where sl.species='mouse' order by p.id"""
    a=defaultdict(list)
    for r in small.execute(q):
        if r[7]=='in' and not r[10] and not r[11]:a[r[6]].append(tuple(r))
    return {k:g for k,g in a.items() if len(g)>=2}
pulses="""select sr.id,sr.ext_id,rr.electrode_id,el.device_id,rr.start_time,rr.stim_name,s.id,s.pulse_number,s.cell_id,s.onset_time,s.amplitude,s.duration,s.n_spikes,s.first_spike_time,s.qc_pass,s.previous_pulse_dt from sync_rec sr cross join recording rr on rr.sync_rec_id=sr.id cross join stim_pulse s on s.recording_id=rr.id cross join electrode el on el.id=rr.electrode_id where sr.experiment_id=?"""
responses="""select p.pair_id,p.id,p.stim_pulse_id,rr.sync_rec_id,el.device_id,c.clamp_mode,c.baseline_potential,c.baseline_current,c.baseline_noise_stdev,c.qc_pass,p.in_qc_pass,f.fit_amp,f.fit_latency,f.fit_nrmse,f.baseline_fit_amp,f.baseline_fit_nrmse,f.dec_fit_reconv_amp,f.baseline_dec_fit_reconv_amp from pulse_response p cross join recording rr on rr.id=p.recording_id cross join electrode el on el.id=rr.electrode_id cross join patch_clamp_recording c on c.recording_id=rr.id left join pulse_response_fit f on f.pulse_response_id=p.id where p.pair_id=?"""
def read(k):
    return json.loads(gzip.decompress((dirn/(str(k)+'.json.gz')).read_bytes()))
def run(label,n):
    import medium
    dirn.mkdir(exist_ok=True)
    db,v=medium.connect()
    rows=inventory()
    for q in (pulses,responses):
        plan=list(db.execute('explain query plan '+q,[1]))
        assert not any('SCAN ' in t[-1] for t in plan),plan
    items=[(k,g)for k,g in rows.items() if g[0][5]==label]
    print('start',label,len(items),time.asctime(),flush=True)
    for i,(k,g) in enumerate(items[:n]):
        target=dirn/(str(k)+'.json.gz')
        if target.exists():
            assert read(k)['routes']==[list(t) for t in g]
            continue
        name=g[0][0];exp=g[0][-1]
        assert list(db.execute("select e.ext_id from experiment e join slice s on e.slice_id=s.id where s.species='mouse' and e.id=?",[exp]))==[(name,)]
        data=list(db.execute(pulses,[exp]))
        look={r[6]:r for r in data}
        assert len(data)==len(look)
        resp=[]
        for r in g:
            assert list(db.execute('select experiment_id,pre_cell_id,post_cell_id from pair where id=?',[r[2]]))==[(exp,r[14],k)]
            for b in db.execute(responses,[r[2]]):
                h=look[b[2]]
                assert h[0]==b[3] and h[3]==r[12] and b[4]==r[13],(h,r,b)
                resp.append(b)
        raw=json.dumps(dict(routes=g,pulses=data,response=resp),separators=(',',':')).encode()
        tmp=target.with_suffix('.tmp')
        tmp.write_bytes(gzip.compress(raw,compresslevel=2,mtime=0));tmp.replace(target)
        print(i+1,k,len(g),len(data),len(resp),hashlib.sha256(raw).hexdigest(),v.src.requests,time.asctime(),flush=True)
if __name__=='__main__':run(sys.argv[1],int(sys.argv[2]))
