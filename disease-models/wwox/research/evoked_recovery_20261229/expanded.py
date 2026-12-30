"""Re-estimation after explicit transcript competition. Match denominator and library settings."""
import csv,json,re,sys,collections
from splice import Path,tab,fc,np
from extension import extra
base={'SLC4A8','SLC4A10','SYN1','SNAP25','SYT1','GAD1','GAD2','SLC32A1','LocalCompetitor'}
def get(ref,out):
    info={}
    for line in (ref/'panel.fa').open():
        if line.startswith('>'):
            meta=dict(re.findall(r' (gene_symbol|transcript_biotype):([^\s]+)',line))
            g=meta.get('gene_symbol')
            if g in base|extra:info[line.split()[0][1:]]=g,meta['transcript_biotype']
    paths=sorted(ref.glob('SRR*/raw/valid'))
    assert len(paths)==6 or ref.name=="ext_compete" and len(paths)>0
    coding=set(r['transcript'] for r in csv.DictReader((out/'terminal_map.tsv').open(),delimiter='\t') if r['class']=='long')
    assert len(coding)==2 and coding<=set(info)
    v=collections.defaultdict(lambda:np.zeros(6))
    for path in paths:
        j=int(path.parent.parent.name[-1])
        assert path.parent.parent.name=='SRR1245354'+str(j)
        n=json.loads((path.parent/'run_info.json').read_text())['n_processed']
        used=set()
        for row in csv.DictReader((path.parent/'abundance.tsv').open(),delimiter='\t'):
            t=row['target_id']
            if t not in info:continue
            g,ty=info[t];used.add(t)
            c=float(row['est_counts'])*1e6/n
            v[g][j]+=c
            if g=='SLC4A8':
                key='long' if t in coding else 'short' if t=='NM_004858.2' else 'partial' if ty=='protein_coding' else 'other'
                v[key][j]+=c
                v[t][j]+=c
        assert used==set(info)
    for j in range(6):
        if not (ref/("SRR1245354"+str(j))/"raw/valid").is_file():
            for a in v.values():a[j]=np.nan
    return v
def main(parent,out):
    rows=[]
    for name in ['quant','ext_short','ext_compete']:
        v=get(parent/name,out)
        assert ('LocalCompetitor' in v)==(name=='ext_compete')
        assert ('short' in v)==(name!='quant')
        for g in sorted(v):
            denoms=['CPM']
            if g in {'SLC4A10','SLC4A8','long','SLC38A1','SLC38A2','GLS','CA7','GABRB2','GABRB3'}:
                denoms+=['SYN1+SNAP25+SYT1','GAD1','GAD2','SLC32A1']
            if g=='SLC4A10':denoms+=['SLC4A8','long']
            if g=='SLC38A1' and 'SLC38A2' in v:denoms+=['SLC38A2']
            for den in denoms:
                denom=np.ones(6) if den=='CPM' else np.prod(np.stack([v[d] for d in den.split('+')]),axis=0)**(1/len(den.split('+')))
                if np.nanmin(denom)<=0:continue
                z=v[g]/denom
                stats=fc(z) if np.isfinite(z).all() else ["NA"]*3
                rows.append([name,g,den,*z,*stats])
    tab(out/'expanded.tsv','model gene reference C1 C2 K1 K2 K3 K4 fold lo hi',rows)
if __name__=='__main__':main(*map(Path,sys.argv[1:]))
