"""Re-use the original transcript rules for extra genes. Separate regions and alleles."""
from pathlib import Path
import numpy as np,sys,csv,hashlib
P=Path(__file__).resolve().parent
source=P.parent/'astro_carbon'
F=Path(sys.argv[1])
raw=source/'analysis.py'
# Run the loader through the cross-model loop only. All outputs stay here.
text=raw.read_text().split("e.save('ratios'")[0]
assert text.count('targets="""')==1
text=text.replace('targets="""','targets="""Slc4a4 Car2 Car4 Car7 Car14 Car12 Car13 Slc4a2 Slc4a7 Slc4a8 Slc9a1 Kcnj10 Ca2 Ca4 Ca7 Ca14 Ca12 Ca13 ')
ctx={'__file__':str(raw)}
exec(compile(text,str(raw),'exec'),ctx)
checks={r['file']:r['sha256'] for r in csv.DictReader(open(source/'inputs.tsv'),delimiter='\t')}
assert len(ctx['files'])==5 and all(checks[k]==v for k,v in ctx['files'])
with (P/'bulk.tsv').open('w') as stream:
    w=csv.writer(stream,delimiter='\t',lineterminator='\n')
    w.writerow('context measure n_control n_loss control_mean loss_mean ratio omit_low omit_high'.split())
    for tag,n in ctx['sizes'].items():
        def get(name):return {l:v for model,l,g,v in ctx['raw'] if model==tag and g==name}
        labels=list(get('Glul'))
        def val(s):
            # Mouse CarN nomenclature corresponds to human CAN in organoids.
            if tag=='W15' and s.startswith('Car'):s='Ca'+s[3:]
            if s=='unit':return np.ones(len(labels))
            d=get(s)
            if list(d)!=labels:return np.full(len(labels),np.nan)
            return np.array(list(d.values()))
        for measure in 'Slc4a4 Car2 Car4 Car7 Car14 Car12 Car13 Slc4a2 Slc4a7 Slc4a8 Slc9a1 Atp1a2 Slc1a2 Slc1a3 Slc38a3 Kcnj10 Slc16a1 Slc16a3 Slc4a4/Atp1a2 Slc4a4/Slc1a3 Slc4a4/Slc1a2 Car2/Slc4a4 Slc4a7/Slc4a4 Slc9a1/Slc4a4 Car2/Slc1a3 Slc4a4/Slc16a1 Slc4a4/astro Car2/astro Car4/astro Car7/astro Car14/astro Car12/astro Car13/astro Slc4a2/astro Slc4a7/astro Slc4a8/astro Slc9a1/astro Atp1a2/astro Slc1a2/astro Slc1a3/astro Slc38a3/astro Kcnj10/astro Slc16a1/astro Slc16a3/astro'.split():
            num,_,den=measure.partition('/')
            div=val(den or 'unit')
            if np.any(div<=0):continue
            z=sum(val(g) for g in num.split('+'))/div
            if not np.all(np.isfinite(z)):continue
            a,b=z[:n],z[n:]
            if not a.sum():continue
            leave=[np.mean(np.delete(b,j))/a.mean() for j in range(len(b))]+[b.mean()/np.mean(np.delete(a,j)) for j in range(n) if np.delete(a,j).sum()>0]
            w.writerow([tag,measure,n,len(b),*np.round([a.mean(),b.mean(),b.mean()/a.mean(),min(leave),max(leave)],5)])
