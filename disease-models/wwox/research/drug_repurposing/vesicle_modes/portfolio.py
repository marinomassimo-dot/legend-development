"""Reconcile the decision against the immutable ranking and combination editions.
Read only public comparison metadata, do not edit the ranked sources.
"""
from tools_vt import *
import subprocess,json
start='a796188370056e4889c885ddde4217c3a13164da'
end='6b0c7a140a5bc6dc7333ba2459adcf8fc469f3f3'
folder='disease-models/wwox/research/'
def opinion(k):
    t=set(k.split('-'))
    if k=='pyruvate-nac':return 'Separate local ATP and assembly protection from residual OFF and ON duration. Require post-demand benefit over each single, VM2 and VM100.'
    if k=='N-acetilcisteina' or 'nac' in t:return 'Separate preventive protection and reversible failure after demand. Neither transmission class has a measured restart response, VM1 and VM100.'
    if k in ('Creatina','Piruvato sodico') or t&{'creatine','pyruvate','nam'}:return 'An actual ATP deficit could matter. A shorter OFF is not guaranteed by ATP availability, and time active is not ATP expenditure. VM2 and VM92.'
    if k in ('Levetiracetam','Brivaracetam'):return 'Vesicle protein binding is not selective control of pump intervals or of excitatory safety. VM36, VM80.'
    if k in ('Ganaxolone','Vigabatrin') or t&{'aut00206','ov350','gln'}:return 'Recruitment, synthesis, unloading and postsynaptic gain can change with unaltered OFF. VM1, VM82 and VM85.'
    if k=='Riboflavina' or t&{'b2','sfn','ggc','dmf'}:return 'No direct evidence for changing an ongoing pause under adequate local ATP. VM43 and VM100.'
    return 'No incremental qualification evidence from this branch.'
def fetch(rev,key):
    return subprocess.check_output(['git','-C',sys.argv[1],'show',rev+':'+folder+key])
def run():
    manifest=[]
    for f in ('scientific_atlas/snapshot_314.tsv','resilience_combinations/2026-12-30.79.json','resilience_combinations/delivery/2026-12-30.79.json'):
        a,b=[fetch(rev,f) for rev in (start,end)]
        assert a==b
        manifest.append((f,len(a),hashlib.sha256(a).hexdigest()))
    write('portfolio_inputs','path bytes sha256',manifest)
    single=[r for r in csv.DictReader(fetch(end,manifest[0][0]).decode().splitlines(),delimiter='\t') if r['scenario']=='base']
    for group in ('crisi','sviluppo'):
        arm=[r for r in single if r['goal']==group]
        assert len(arm)==len(set(r['compound'] for r in arm))==116 and {r['qualified']for r in arm}=={'no'}
    write('portfolio_single','goal compound rank score qualified added_shift assessment',[[r['goal'],r['compound'],r['rank'],r['score'],r['qualified'],0,opinion(r['compound'])]for r in single])
    base=json.loads(fetch(end,manifest[1][0]))
    rows=json.loads(fetch(end,manifest[2][0]))['rows']
    byid={r['id']:r for r in rows}
    assert len(base)==len(rows)==len(byid)==88 and {r['id'] for r in base}==set(byid)
    assert sum(r['tier']=='H' for r in rows)==48
    for r in base:
        v=byid[r['id']]
        assert v['base_rank']==r['rank'] and all((v[f] is None)==(v['tier']=='H')for f in ('rank','base_rank'))
    write('portfolio_pairs','id mechanism delivery tier mechanism_shift delivery_shift assessment',[[r['id'],r['base_rank'],r['rank'],r['tier'],0,0,opinion(r['id'])]for r in rows])
if __name__=='__main__':run()
