"""Offline cross-table checks. No cache, Git or third-party libraries needed."""
from pathlib import Path
import math,csv,hashlib,collections,json,re,sys,ast,subprocess
from xml.etree import ElementTree
if not __debug__: raise RuntimeError("Enable assertions for this validation.")
root=Path(__file__).resolve().parent
def table(name):
    with (root/(name+'.tsv')).open() as f:
        return list(csv.DictReader(f,delimiter='\t'))
def one(name,**keys):
    row,=[r for r in table(name)if all(r[k]==str(v)for k,v in keys.items())]
    return row
def close(a,b,tol=1e-6): assert abs(float(a)-float(b))<tol,(a,b)
def two_sided(t,df):
    # Independent angular integration of the two-sided Student probability.
    h=math.pi/2
    def integrate(w):
        n=16384
        return sum(math.sin(w*(i+.5)/n)**(df-1)for i in range(n))*w/n
    return integrate(h-math.atan(abs(t)/math.sqrt(df)))/integrate(h)
def main():
    fs=list(root.glob('*.tsv'))
    assert len(fs)==206
    for p in fs:
        with p.open() as f:
            it=csv.reader(f,delimiter='\t');h=next(it)
            assert len(set(h))==len(h) and all(len(r)==len(h) for r in it),p
    for p in root.glob('*.py'): ast.parse(p.read_text(),filename=str(p))
    print(len(fs),'tables with consistent columns')
    raw=table('archived_counts')
    assert len(set(r['run']for r in raw))==len(raw)==6
    assert sum(int(r['reads'])for r in raw)==252931601
    assert all(int(r['bases'])==86*int(r['reads'])for r in raw)
    fly={r['run']:r for x in ['FG','HI','JK']for r in table('family_input_'+x)}
    mate=table('mate_family_input_FG')
    assert len(fly)==24 and sum(int(r['r1'])for r in fly.values())==166951680
    assert len(mate)==8 and sum(int(r['r2'])for r in mate)==54668413
    assert all(fly[r['run']]['r1']==r['r2'] for r in mate)
    print('6 human libraries, 24 fly libraries, 8 opposite ends of shared fragments')
    for assay in ['assembled','V1D']:
        for arm in ['lower','upper']:
            a,b=[one('slice_groups',measure=assay,arm=k)for k in ('challenge',arm)]
            y=one('slice_unequal',measure=assay,arm=arm)
            delta=float(b['mean'])-float(a['mean'])
            close(delta,y['delta'])
            se=[float(t['sd'])**2/int(t['n'])for t in (a,b)]
            df=sum(se)**2/sum(x*x/(int(t['n'])-1)for x,t in zip(se,(a,b)))
            close(df,y['df']);close(delta/math.sqrt(sum(se)),y['t'])
            close(min(1,6*two_sided(float(y['t']),df)),y['adjusted_six'])
            if assay=='assembled':
                v=one('duty_limit',arm=arm,ratio_needed_case='mean')
                close(100*delta/float(b['mean']),v['percent_decrease_to_cancel'])
                close(float(v['other_factors_at_equality'])*float(v['assembled_ratio']),1)
    for r in table('duty'):
        for k in ['before','after']:
            close(1/(1+float(r['off_'+k+'_s'])/float(r['on_'+k+'_s'])),r['fitted_share_'+k])
    for r in table('pump_background'):
        close(float(r['test'])-float(r['ref']),r['delta'])
        if r['end']=='500':assert float(r['delta'])<0
    print('Slice summaries, unequal-variance tails, quench directions and model thresholds consistent')
    for r in table('own_target'):
        close(r[r['label']],r['self_pooled'])
        close(2/(1/float(r['self_NT'])+1/float(r['self_ST'])),r['self_pooled'])
        p=one('path_support',bands=r['bands'],label=r['label'])
        q=one('own_support',bands=r['bands'],guide_label=r['label'])
        assert p['shared']==q['mass'] and p['litters']==q['litters']
    for r in table('path_test'):
        close((float(r['correct_A'])+float(r['correct_B']))/2,r['balanced'])
    for r in table('shaft_random'):
        assert int(r['hits'])<=int(r['max_hits'])<=int(r['n'])
    for r in table('visibility_pv'):
        if r['weighting']=='profiles_in_litter':continue
        t=one('shaft_cells',subset='PV',depth=5,state=0,method=r['weighting'],feature='Atp6v1f_Atp6v1d')
        close(r['observed'],t['W_over_NT' if r['comparator']=='1' else 'W_over_ST'])
        if r['scenario']=='unchanged': close(r['below_unchanged025'],.025,.0001)
    print('Paired denominators, label support, classification and assignment tails checked')
    g=table('portfolio_single');pairs=table('portfolio_pairs')
    assert sorted(collections.Counter(r['goal']for r in g).values())==[116,116]
    assert all(r['qualified']=='no'and r['added_shift']=='0'for r in g)
    assert len(pairs)==88 and sum(r['tier']=='H'for r in pairs)==48
    assert all(r['mechanism_shift']==r['delivery_shift']=='0'for r in pairs)
    nodes=[json.loads(p.read_bytes())for p in root.glob('*.finding.json')]
    ids={r['id'] for r in nodes}
    assert len(nodes)==len(ids)==37
    for r in nodes:
        body=(root/r['source']).read_bytes()
        assert hashlib.sha1(b'blob '+str(len(body)).encode()+b'\0'+body).hexdigest()==r['source_blob']
        assert body.splitlines()[r['line']-1].lstrip()[:1].isdigit()
        assert all(t[8:] in ids for t in r['related']if t.startswith('finding:vesicle-thiol-'))
    ElementTree.parse(root/'contrast.svg')
    assert subprocess.check_output([sys.executable,'-B',str(root/'contrast_plot.py'),str(root)])==(root/'contrast.svg').read_bytes()
    print(len(nodes),'local findings with verified source anchors, portfolio and SVG checked')
if __name__=='__main__':main()
