"""Public Allen r2.1 mouse candidate connections (including unresolved decisions). CACHE OUT."""
from synapse279 import *
def dataset(q):
    db=connect(q)
    cmd='''select p.id,p.pre_cell_id,p.post_cell_id,p.experiment_id,e.slice_id,a.cre_type,p.has_synapse,p.has_electrical,p.has_polysynapse,p.distance,p.n_in_test_spikes,z.synapse_type,z.latency,z.psp_amplitude,z.psp_rise_time,d.qc_pass,e.target_region,e.acsf,e.target_temperature
    from pair p left join synapse z on z.pair_id=p.id left join dynamics d on d.pair_id=p.id'''+SOURCE[SOURCE.index(' join cell a'):]+'''and a.cre_type in ('pvalb','sst') and b.cell_class_nonsynaptic='ex' '''
    rows=[dict(x)for x in db.execute(cmd)]
    assert len(set(r['id']for r in rows))==len(rows)
    return rows
def vec(d):
    def arr(k):return np.array([r[k]for r in d],float)
    yes=arr('has_synapse')==1
    inh=yes & np.array([r['synapse_type']=='in' for r in d])
    base=np.array([r['target_region']=='VisP' and r['acsf']=='1.3mM Ca & 1mM Mg' and r['target_temperature']==32 for r in d])
    return np.array([r['cre_type'] for r in d]),arr('distance')*1e6,arr('n_in_test_spikes'),np.isnan(arr('has_synapse')),yes,inh,arr('latency')*1e3,arr('psp_rise_time')*1e3,arr('psp_amplitude')*-1e3,arr('qc_pass')==1,base
def main(q,out):
    d=dataset(q);gd,dist,test,unk,yes,inh,lat,rise,mv,qc,main=vec(d)
    output=[]
    for group in ('pvalb','sst'):
        for context,base in [('unfiltered',np.ones(len(yes),bool)),('core',main)]:
            for a,b in [(-1,500),(0,100),(100,200),(200,500),(-1,np.inf)]:
                for t in (0,10,50,100):
                    ok=base&(gd==group)&(test>=t)
                    if b!=np.inf:ok&=(dist>=a)&(dist<b)
                    for limit in [1,1.5,2]:
                        prompt=inh&(lat>0)&(lat<=limit)
                        missing=inh&~(lat>0)
                        quick=prompt&np.isfinite(mv)&(mv>=.2)
                        valid=ok&inh&np.isfinite(mv)
                        if not ok.any():continue
                        output.append([group,context,a,b,t,limit,ok.sum(),len(set(r['slice_id']for r,m in zip(d,ok)if m)),sum(ok&unk),sum(ok&yes),sum(ok&inh),sum(ok&missing),sum(ok&prompt),sum(valid),sum(valid&prompt),sum(ok&quick),sum(ok&inh&qc),sum(ok&prompt&qc),sum(ok&prompt)/ok.sum(),sum(ok&(prompt|missing|unk))/ok.sum(),np.mean(mv[valid])if valid.any()else np.nan,sum(ok&((dist>=500)|~(dist>=0)))])
    dump(out/'selection389.tsv','class context min_um max_um min_test onset_ms pairs slices unresolved connected inhibitory no_latency by_deadline amplitude both amplitude_ge_0p2_by_deadline qc qc_by_deadline lower label_upper mean_mV_valid odd_dist',output)
if __name__=='__main__':main(*map(Path,sys.argv[1:]))
