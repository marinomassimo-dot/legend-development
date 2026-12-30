"""Edition reconciliation. No score updates are written to source files."""
from common import *
import json,subprocess,os
rev="68ce5503581419550a0177bc323c2ec5a787cc89"
def content(f):
    root=os.environ.get('ROOT') or subprocess.check_output(['git','rev-parse','--show-toplevel'],text=True).strip()
    assert f.parts[:2]==('..','..')
    src=Path('disease-models/wwox/research',*f.parts[2:])
    return subprocess.check_output(['git','-C',root,'show',rev+':'+str(src)],text=True)
base=Path('../../scientific_atlas/snapshot_314.tsv')
p=Path('../../resilience_combinations')
def edition(name):
    mechanism=json.loads(content(p/(name+'.json')))
    delivery=json.loads(content(p/'delivery'/(name+'.json')))
    rows={r['id']:r for r in delivery['rows']}
    assert len(mechanism)==len(rows)==len(delivery['rows']) and delivery['method']['version']==name
    assert {r['id'] for r in mechanism}==set(rows)
    for r in mechanism:assert rows[r['id']]['base_rank']==r['rank']
    return rows
def comment(k):
    if k=='pyruvate-nac':return 'Separate direct peroxide removal, local energy and terminal glutathione. Neither partner has a matched WWOX rescue. RA25-28.'
    if k=='N-acetilcisteina' or 'nac' in k.split('-'):return 'Only conditional on redox-sensitive pump inhibition and terminal delivery. Nitrosothiol precedent opposes universal transfer. RA26-28.'
    if 'gln' in k:return 'Require normal initial gradient, inadequate cytosolic GABA and useful output without excess excitation. RA11.'
    if k in ('Creatina','Piruvato sodico') or {'creatine','pyruvate'} & set(k.split('-')):return 'Energy comparison contingent on a local shortfall during retrieval. No rescue assumed at matched energy. RA1 and RA27.'
    if k=='Vigabatrin':return 'Raising tonic GABA need not restore phasic delivery. RA11.'
    if k in ('Levetiracetam','Brivaracetam'):return 'Demand and vesicle traffic can change independently of cargo. No direct coat correction identified.'
    if k=='Ganaxolone' or 'ganaxolone' in k:return 'Recipient response cannot identify the upstream lesion. RA12.'
    return 'No matched evidence for an additional shift from reacidification.'
def run():
    old=edition('2026-12-30.42')
    new=edition('2026-12-30.63')
    assert set(old)<=set(new)
    data=[]
    for k,v in new.items():
        w=old.get(k,{})
        row=[k,'added' if not w else 'shared']
        for field in ('base_rank','rank'):
            a,b=w.get(field),v[field]
            row.extend([a,b,b-a if a is not None and b is not None else None])
        row.extend([w.get('tier'),v['tier'],0,0,comment(k)])
        data.append(row)
    assert len(data)==88 and set(old)==set(new)
    for k in new:
        for source in (old,new):
            assert all((source[k][f] is None)==(source[k]['tier']=='H')for f in ('rank','base_rank'))
        assert all(old[k][f]==new[k][f]for f in ('rank','base_rank','tier'))
    assert sum(r['tier']=='H' for r in new.values())==48
    save('review_pairs.tsv','id membership initial_mechanism closing_mechanism edition_change initial_delivery closing_delivery delivery_edition_change initial_tier closing_tier additional_mechanism_shift additional_delivery_shift decision',data)
    rows=[r for r in csv.DictReader(content(base).splitlines(),delimiter='\t') if r['scenario']=='base']
    for group in ('crisi','sviluppo'):
        arm=[r for r in rows if r['goal']==group]
        assert len(arm)==len(set(r['compound'] for r in arm))==116
        assert {r['qualified'] for r in arm}=={'no'}
    save('review_single.tsv','goal compound rank score qualified additional_shift decision',[[r['goal'],r['compound'],r['rank'],r['score'],r['qualified'],0,comment(r['compound'])] for r in rows])
if __name__=='__main__':run()
