"""One fixed filter applied to both references, plus calibration to complete read sets."""
from splice import Path,tab,fc,np
import csv,sys,re
from settings import validate
def main(parent,out):
    validate(parent)
    d=parent/'restricted'
    long={r['transcript'] for r in csv.DictReader((out/'terminal_map.tsv').open(),delimiter='\t') if r['class']=='long'}
    assert len(long)==2
    table=list(csv.DictReader((out/'expanded.tsv').open(),delimiter='\t'))
    rows=[]
    def inputs(k,g,den):
        r=next(r for r in table if (r['model'],r['gene'],r['reference'])==(k,g,den))
        return np.array([np.nan if r[c]=='NA' else float(r[c]) for c in ['C1','C2','K1','K2','K3','K4']])
    x={}
    for k in ('ext_short','ext_compete'):
        ids={}
        for line in (parent/k/'panel.fa').open():
            if line.startswith('>'):
                m=re.search(r' gene_symbol:(SLC4A8|SLC4A10|LocalCompetitor)( |$)',line.strip())
                if m:ids[line.split()[0][1:]]=m[1]
        assert long<=set(ids)
        vals={g:np.zeros(6) for g in ['SLC4A8','SLC4A10','long','short','selected','input']}
        if k=='ext_compete':vals['LocalCompetitor']=np.zeros(6)
        for j in range(6):
            acc='SRR1245354'+str(j)
            q=d/k/acc
            assert (q/'valid').is_file()
            n,s,w=map(int,(d/(acc+'.txt')).read_text().split())
            vals['selected'][j]=s
            vals['input'][j]=n
            used=set()
            for row in csv.DictReader((q/'abundance.tsv').open(),delimiter='\t'):
                name=row['target_id']
                if name in ids:
                    used.add(name)
                    count=float(row['est_counts'])*1e6/n
                    vals[ids[name]][j]+=count
                    if name in long:vals['long'][j]+=count
                    if name=='NM_004858.2':vals['short'][j]+=count
            assert set(ids)==used
        for g,v in vals.items():
            raw=g in ('selected','input')
            for den in (['CPM','SLC4A8','long'] if g=='SLC4A10' else ['reads' if raw else 'CPM']):
                z=v if den in ('CPM','reads') else v/vals[den]
                x[k,g,den]=z
                rows.append([k,g,den,*z,*(['NA']*3 if raw else fc(z))])
                if not raw:
                    baseline=inputs(k,g,den)
                    ratio=np.divide(z,baseline,out=np.full_like(z,np.nan),where=baseline>0)
                    rows.append(['filter_over_full_'+k,g,den,*ratio,*(['NA']*3 if np.isnan(ratio).any() else fc(ratio))])
    for (k,g,den),z in x.items():
        if k=='ext_short' and den!='reads' and min(z)>0:
            effect=x['ext_compete',g,den]/z
            rows.append(['compete_over_short',g,den,*effect,*fc(effect)])
    tab(out/'paired_competition.tsv','model gene ref C1 C2 K1 K2 K3 K4 fold omitLow omitHigh',rows)
if __name__=='__main__':main(*map(Path,sys.argv[1:]))
