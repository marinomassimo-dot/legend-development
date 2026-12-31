"""Denominators and latency support for an inhibitory relay in the public mouse archive."""
from neighbor import inventory,read,connect
from pathlib import Path
from collections import defaultdict
from ordinals import save
from choices import rows
import sys,os
def run(out):
    db=connect(Path(os.environ['SYNDB']))
    groups={k:g for k,g in inventory().items() if g[0][5]=='in'}
    route={r[2]:r for g in groups.values()for r in g}
    st=defaultdict(list)
    for x in rows(out/'interleaved.tsv'):
        if x['cls']=='in':st[int(x['target'])].append(x)
    a=[];b=[];c=[]
    for k,g in groups.items():
        oo=list(db.execute("""select p.id,p.pre_cell_id,p.post_cell_id,co.cell_class_nonsynaptic,p.n_in_test_spikes,p.has_synapse,p.has_electrical,p.has_polysynapse,sy.synapse_type
            from pair p join cell co on co.id=p.post_cell_id left join synapse sy on p.id=sy.pair_id
            where p.pre_cell_id=? and co.cell_class_nonsynaptic='ex' order by p.id""",[k]))
        linked={o[2]:o[0]for o in oo if not o[6]and not o[7]and o[8]=='in'}
        a.append([g[0][1],k,len(oo),sum((r[4]or 0)>0 for r in oo),len(linked),len(st[k])])
        if not linked:continue
        d=read(k);sr=defaultdict(list)
        for p in d['pulses']:sr[p[0],p[3]].append(p)
        for r in g:
            for e in linked.keys()-{r[14]}:
                alt,=db.execute('select synapse_type from pair p left join synapse sy on p.id=sy.pair_id where p.pre_cell_id=? and p.post_cell_id=?',[r[14],e])
                b.append([r[1],r[14],k,e,r[2],linked[e],alt[0] or 'NA'])
        for x in st[k]:
            rec=int(x['rec']);r=route[int(x['pair'])]
            if not linked.keys()-{r[14]}:continue
            u=sorted(sr[rec,r[12]],key=lambda t:t[9])
            assert u[0][6]==int(x['pulse'])
            lag=[round((l[9]-u[8][9])*1000,3)for l in sr[rec,r[13]] if l[9]>u[8][9]]
            c.append([r[1],k,r[2],rec,x['mode'],x['strict'],x['gap'],x['other'],min(lag,default='NA'),int(any(10<=l<=100 for l in lag)),int(bool(lag) and min(lag)<=(u[-1][9]-u[8][9])*1e3+.5)])
    save(out/'relay.tsv','slice middle ex_pairs any_test linked opportunities',a)
    save(out/'relay_paths.tsv','slice sender middle receiver in_pair out_pair direct_type',b)
    save(out/'relay_times.tsv','slice middle in_pair rec mode strict gap other next_ms trigger10_100 before_train_end',c)
if __name__=='__main__':run(Path(sys.argv[1]))
