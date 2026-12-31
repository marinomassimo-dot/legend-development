"""Standard library checks on the frozen derivatives. Does not reconstruct traces or resequence."""
import csv
from collections import defaultdict
from pathlib import Path
from statistics import mean,geometric_mean
from math import isclose

root=Path(__file__).parent
def table(n):
    with (root/(n+'.tsv')).open()as f:
        return list(csv.DictReader(f,delimiter='\t'))

def test(tag):
    rows=table(tag+'pairs')
    values={}
    for x in rows:
        key=(x['quality'],x['gene'],x['gsm'],x['srr'])
        assert key not in values
        a,b,c,d=map(int,(x['E'],x['B'],x['L'],x['R']))
        values[key]=[100*a/(a+b),100*c/(c+d)]
        for col,v in zip(['entry','exit'],values[key]):
            assert isclose(v,float(x[col]),abs_tol=5.1e-6)
    meta=table(('r2' if tag=='r1' else tag)+'qc')
    gsm=sorted(set(x['gsm']for x in meta))
    assert len(meta)==len(set(x['srr']for x in meta))==20 and len(gsm)==10
    key={(x['gsm'],x['run_order']):x for x in meta}
    cnt=0
    for d in table(tag+'delta'):
        if d['metric']not in ('entry','exit'):continue
        omit={'all':[],'flag_out':[4],'outside':[1,6],'both_out':[1,4,6]}[d['subset']]
        keep=[x for i,x in enumerate(gsm)if i not in omit]
        g={}
        for x in keep:
            v=[values[d['quality'],d['gene'],x,key[x,k]['srr']][int(d['metric']=='exit')] for k in ('1','2')]
            g[x]=[v[1]-v[0],*v][int(d['order'])]
        def diff(remove='',sex=None):
            m=defaultdict(list)
            for x in keep:
                info=key[x,'1']
                if x!=remove and (sex is None or info['sex']==sex):m[info['label']].append(g[x])
            if not m['P47T'] or not m['WT']:return None
            return mean(m['P47T'])-mean(m['WT'])
        loo=[diff(x)for x in keep]
        assert int(d['n'])==len(keep)
        for k,r in zip(('gap','omit_low','omit_high','male_gap','female_gap'),
                       (diff(),min(loo),max(loo),diff(sex='M'),diff(sex='F'))):
            if r is None:assert d[k]=='-'
            else:assert abs(float(d[k])-r)<5.1e-7,(d,r)
        cnt+=1
    print(tag,len(values),'site pairs,',cnt,'direction and sensitivity rows')

def checks():
    cultures=table('doc_library')
    out=[]
    for d in table('doc_bulk'):
        if d['gene']!='DOC2A'or d['ref']!='paralog':continue
        m=defaultdict(list)
        for i in cultures:
            if i['model']==d['model']:m[i['group']].append(float(i['DOC2A'])/float(i['DOC2B']))
        q=geometric_mean(m['ko'])/geometric_mean(m['ctrl'])
        assert abs(float(d['fold'])-q)<2e-6
        out.append(q)
    assert len(out)==5
    print('Doc2a/Doc2b',*(round(x,3)for x in out))
    ids=[]
    for name in ('first','second','third'):
        ids.extend(z['experiment']for z in table(name+'_files')if z['status']=='pass')
        print(name,[(z['window'],z['positive'],z['experiments'],z['median']) for z in table(name+'_paired')
            if z['rule']=='main'and z['signal']=='difference'and z['window']in ('first','late')])
    assert len(set(ids))==len(ids)==100
    for z in table('branch_joint'):
        assert int(z['experiments'])==sum(int(z[k])for k in ('both_positive','neither_positive','only_a','only_b'))
    for z in table('injection'):
        assert int(z['experiments'])==sum(int(z[k])for k in ('reference','amount','timing'))
    s={i['scenario']:i for i in table('injected')if i['scale']=='3'}
    assert s['timing']['prompt_pA']==s['amount']['prompt_pA']
    assert abs(float(s['timing']['area_to_235_pAms'])-float(s['reference']['area_to_235_pAms']))<.00001
    print('trace labels, joint signs, signal totals and template counts checked')
if __name__=='__main__':
    if not __debug__:raise RuntimeError('Assertions must be enabled.')
    checks()
    for tag in ('r1','r2','ctx','ctxr2'):test(tag)
