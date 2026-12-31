"""Public mouse only. Restrict indexed reads to predeclared mouse experiment and driver."""
from quad import *
import medium
from datetime import datetime,timezone
def extract(db,r,detail=False):
    probe="""select e.ext_id,sl.species,p.pre_cell_id,p.post_cell_id,el.id,el.device_id from pair p join cell c on c.id=p.pre_cell_id join electrode el on el.id=c.electrode_id join experiment e on p.experiment_id=e.id join slice sl on sl.id=e.slice_id where p.id=?"""
    sql="""select sr.ext_id,s.pulse_number,s.onset_time,s.n_spikes,s.first_spike_time,s.duration,s.amplitude,rr.sample_rate,s.cell_id,s.id from recording rr cross join sync_rec sr on sr.id=rr.sync_rec_id cross join stim_pulse s on rr.id=s.recording_id where rr.electrode_id=? and s.amplitude>0.001 order by sr.ext_id,s.pulse_number"""
    meta=np.load(root/'crossed'/(r['ext_id']+'.'+str(r['postid'])+'.npz'))['meta']
    times={(int(i),int(d)):(float(t),float(rate))for i,d,_,rate,_,_,_,t,*_ in meta}
    pts=[m for m,_,_ in paired(r)]
    found=[]
    for driver,k,p in (('A','preid',r['pair_id']),('B','pre2',int(r['negative'].split(',')[0]))):
        exp,species,cell,post,el,d=next(db.execute(probe,[p]))
        assert (exp,species,d)==(r['ext_id'],'mouse',r[k])
        rows={}
        for sw,pl,t,ns,st,dur,amp,hz,cid,pulse in db.execute(sql,[el]):
            assert cid is None or cid==cell
            assert pl not in rows.setdefault(int(sw),{})
            rows[int(sw)][pl]=[t,ns,st,dur,amp,hz,pulse]
        for m in pts:
            sw=m['sweep'];tt,hz=times[sw,d]
            rec=rows.get(sw,{})
            flag='pass'
            if not all(j in rec for j in range(9)):flag='missing'
            elif max(abs(rec[j][0]-tt-(j*.05 if j<8 else .35+m['gap']*.001)) for j in range(9))>2.1/hz:flag='clock'
            elif any(rec[j][5] is not None and abs(rec[j][5]-hz)>1 for j in range(9)):flag='rate'
            counts=[];delays=[];verification=[]
            if flag=='pass':
                for j in range(9):
                    t,ns,st,dur,amp,_,pulse=rec[j]
                    if ns is None or (ns>0 and st is None):flag='unscored';break
                    counts.append(ns);delays.append((st-t)*1e3 if st is not None else None)
                    if detail:
                        tags=sorted(x for x, in db.execute('select max_slope_time from stim_spike where stim_pulse_id=?',[pulse]) if x is not None)
                        assert ns==len(tags) and (not tags or abs(tags[0]-st)<1e-8)
                        qc=dict(db.execute('select pair_id,in_qc_pass from pulse_response where stim_pulse_id=?',[pulse]))
                        bx,ay,by=map(int,r['negative'].split(','))
                        qx,qy=(r['pair_id'],ay) if driver=='A' else (bx,by)
                        verification.append([[round((v-t)*1e3,5)for v in tags],round(dur*1e3,5),qc.get(qx,-1),qc.get(qy,-1)])
                    if st is not None:assert -.2<(st-t)*1e3<dur*1e3+2
            found.append(dict(hold=m['hold'],sweep=sw,driver=driver,status=flag,verification=verification,hz_known=sum(v[5] is not None for v in rec.values()),ns=counts,ms=delays))
    return found
def get():
    detail='detail' in sys.argv
    folder=root/('detail' if detail else 'anchor');folder.mkdir(exist_ok=True)
    db,v=medium.connect()
    for j,r in selected():
        p=folder/(r['ext_id']+'.json')
        if not (root/'crossed'/(r['ext_id']+'.npz')).exists() or p.exists():continue
        obs=extract(db,r,detail)
        p.write_text(json.dumps(obs)+'\n')
        print(datetime.now(timezone.utc).isoformat(timespec='seconds'),j,Counter(q['status'] for q in obs),v.src.requests,flush=True)
if __name__=='__main__':get()
