"""Exploratory cell composition stress tests. No cell number or rate estimates."""
import csv,sys,gzip,hashlib,xlrd
from pathlib import Path
import numpy as np
P=Path(__file__).parent
F=Path(sys.argv[1])
markers={'astro':'Aqp4 Aldh1l1 Sox9 Gja1 Aldoc S100b Itpr2 Gpc5','glia':'Aldh1l1 Aqp4 Gja1','vas':'Cldn5 Flt1 Pecam1 Kdr','mature':'Mbp Mag Mog Plp1','lineage':'Sox10 Olig1 Olig2','neur':'Rbfox3 Snap25 Syt1 Tubb3','ex':'Slc17a7 Camk2a'}
targets='Slc4a4 Car2 Car4 Car7 Car14 Slc9a1 Slc4a7'.split()
with (P/'reference.tsv').open('w') as stream:
 w=csv.writer(stream,delimiter='\t',lineterminator='\n')
 w.writerow(['file','sha256','column',*targets])
 for src in sorted((F/'geo/GSE52564_raw').glob('*.xls.gz')):
    if '_WC' in src.name:continue
    sh=xlrd.open_workbook(file_contents=gzip.decompress(src.read_bytes())).sheet_by_index(0)
    d=dict(zip(sh.col_values(0)[1:],sh.col_values(1)[1:]))
    w.writerow([src.name,hashlib.sha256(src.read_bytes()).hexdigest(),sh.cell_value(0,1),*[d.get(g,'NA') for g in targets]])
source=P.parent/'astro_carbon/analysis.py'
s=source.read_text().split("e.save('ratios'")[0]
s=s.replace('targets="""','targets="""'+' '.join(targets)+' Ca2 Ca4 Ca7 Ca14 ')
s=s.replace('use=set(targets','panels.update('+repr(markers)+')\nuse=set(targets')
ctx={'__file__':str(source)}
exec(compile(s,str(source),'exec'),ctx)
checks=dict(list(csv.reader((P.parent/'astro_carbon/inputs.tsv').open(),delimiter='\t'))[1:])
assert all(checks[k]==v for k,v in ctx['files'])
with (P/'mixture.tsv').open('w') as stream:
 w=csv.writer(stream,delimiter='\t',lineterminator='\n')
 w.writerow('context gene panel control loss ratio drop_marker_min drop_marker_max drop_library_min drop_library_max'.split())
 for label,n in ctx['sizes'].items():
    raw={}
    for m,l,g,v in ctx['raw']:
        if m==label:raw.setdefault(g,{})[l]=v
    labs=list(raw['Glul'])
    for target in targets:
        t=target.replace('Car','Ca') if label=='W15' else target
        if t not in raw:continue
        for k,b in markers.items():
            if not all(g in raw for g in b.split()):continue
            base=np.array([[raw[g][l] for l in labs] for g in b.split()])
            if base.min()<=0:continue
            def values(a):return np.array([raw[t][l] for l in labs])/np.exp(np.log(a).mean(axis=0))
            def ratio(v):return v[n:].mean()/v[:n].mean()
            v=values(base)
            drop=[ratio(values(np.delete(base,i,axis=0))) for i in range(len(base))]
            omit=[np.delete(v[n:],i).mean()/v[:n].mean() for i in range(len(v)-n)]+[v[n:].mean()/np.delete(v[:n],i).mean() for i in range(n)]
            w.writerow([label,target,k,n,len(labs)-n,*np.round([ratio(v),min(drop),max(drop),min(omit),max(omit)],4)])
