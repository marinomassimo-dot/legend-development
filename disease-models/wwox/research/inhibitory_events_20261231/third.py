"""Look for signed two-edge paths, independent class labels and opportunities to test a third cell."""
from neighbor import read,inventory,connect
from choices import rows
from ordinals import save
from pathlib import Path
import os,sys
def run(out):
    db=connect(Path(os.environ['SYNDB']))
    pairs=[v for v in rows(out/'voltage_pairs.tsv')if v['cap']=='60' and v['cls']=='in']
    panel=[];sweeps=[];targets=[]
    for k in sorted({int(v['target'])for v in pairs}):
        d=read(k);u=[v for v in pairs if int(v['target'])==k]
        route,=[r for r in d['routes']if str(r[2])==u[0]['pair']]
        assert route[5]=='in' and all(v['pair']==u[0]['pair']for v in u)
        eq="""select p.id,p.post_cell_id,co.cell_class_nonsynaptic,p.n_in_test_spikes,p.has_synapse,p.has_electrical,p.has_polysynapse,sy.synapse_type,c.cre_type
            from pair p join cell c on p.pre_cell_id=c.id join cell co on co.id=p.post_cell_id
            left join synapse sy on p.id=sy.pair_id where p.pre_cell_id=? order by p.id"""
        oo=list(db.execute(eq,[k]));z=[]
        for o in oo:
            test=int(o[2]=='ex' and o[1]!=route[14])
            linked=int(test and not o[5] and not o[6] and o[7]=='in')
            panel.append([route[1],k,route[14],*[i if i!=None else 'NA' for i in o],test,linked])
            if test:z.append((o,linked))
        targets.append([route[1],k,route[12],route[13],oo[0][-1],len(u),len(z),sum((r[3]or 0)>0 for r,l in z),sum(l for r,l in z)])
        for p in u:
            for a in ('long','short'):
                rec=int(p[a])
                w=[r for r in d['pulses']if r[0]==rec]
                sender=sorted([r for r in w if r[3]==route[12]],key=lambda r:r[9])
                assert len(sender)>=9 and sender[8][7]==8 and sender[8][12]==1
                t=sender[8][13]
                rel=[round((r[9]-t)*1e3,4)for r in w if r[3]==route[13]]
                sweeps.append([route[1],k,rec,a,len(rel),sum(v<0 for v in rel),sum(10<=v<=100 for v in rel),sum(0<=v<=500 for v in rel),min((v for v in rel if v>0),default='NA')])
    save(out/'downstream.tsv','slice middle sender pair next nextclass in_test connected electrical poly type cre eligible linked',panel)
    save(out/'third.tsv','slice middle send_ch middle_ch cre matches next_ex any_test next_in_to_ex',targets)
    save(out/'third_sweep.tsv','slice middle sync side middle_commands earlier later10_100 later0_500 first_later_ms',sweeps)
if __name__=='__main__':run(Path(sys.argv[1]))
