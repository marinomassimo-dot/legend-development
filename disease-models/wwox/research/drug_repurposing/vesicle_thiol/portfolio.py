"""Reconcile the decision against the immutable ranking and combination editions.
Read only public comparison metadata, do not edit the ranked sources.
"""
from tools_vt import *
import subprocess,json
start='fedcf2e6963a25632b8fc8204acb146bd447b887'
end='25ac2fc17e8350941a62405de19473bbf57287aa'
folder='disease-models/wwox/research/'
def opinion(k):
    t=set(k.split('-'))
    if k=='pyruvate-nac':return 'Separate ATP recovery and thiol supply. No added effect of the pair tested in the cited terminal work. VT17, VT48.'
    if k in ('N-acetilcisteina','nac-sfn') or 'nac' in t:return 'NAC as reference only. High-exposure assembly prevention, contrary tracer release. Require post-deficit recovery over singles. VT16, VT37–39, VT48.'
    if 'ggc' in t or k=='γ-L-glutammil-L-cisteina':return 'Separate precursor entry, cleavage and GSS from recycling and direct peroxide effects. VT10–13, VT46.'
    if 'az67' in t:return 'Target elevation conditional on context, ATP-coupled respiration unresolved in transfer. VT29–33.'
    if k=='Riboflavina' or 'b2' in t:return 'Available GSR RNA does not establish a flavin or NADPH limit, nor augmentation of a partner. VT7, VT26, VT30.'
    if 'sfn' in t or 'dmf' in t:return 'No measured additional cargo recovery at comparable input. Separate delayed induction and source cell. VT11–14.'
    if k in ('Creatina','Piruvato sodico') or t&{'creatine','pyruvate'}:return 'Only for an actual local energy deficit. ATP supply alone need not restore proton transport. VT17, VT40.'
    if k in ('Ganaxolone','Vigabatrin','Levetiracetam','Brivaracetam') or t&{'aut00206','ov350','gln'}:return 'Separate recruitment, content, fusion, postsynaptic gradient and excitatory cost. VT16–18, VT43, VT48.'
    return 'No incremental qualification evidence from these branch tests.'
def fetch(rev,key):
    return subprocess.check_output(['git','-C',sys.argv[1],'show',rev+':'+folder+key])
def run():
    manifest=[]
    for f in ('scientific_atlas/snapshot_314.tsv','resilience_combinations/2026-12-30.63.json','resilience_combinations/delivery/2026-12-30.63.json'):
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
