"""Re-estimate Bcan from annotated transcripts with and without the short coding entry."""
from pv_transfer import save
import csv, gzip, numpy as np,sys
from pathlib import Path
import astrostate
_,paths,*_=astrostate.read()
ref={}
with gzip.open(next(p for p in paths if p.name.endswith('.fa.gz')),'rt') as f:
    for l in f:
        if l.startswith('>') and 'gene_symbol:Bcan ' in l:
            ref[l.split()[0][1:]]=l.split('transcript_biotype:')[1].split()[0]
rows=[]
for study,c,k in [('GSE158681','S_Ctrl_','S_KO_'),('GSE158682','CRTX_S_Ctrl_','CRTX_S_KO_')]:
    with gzip.open(next(p for p in paths if p.name.startswith(study)),'rt') as f:
        t=csv.reader(f,delimiter='\t')
        hdr=next(t)
        keep=[i for i,h in enumerate(hdr) if h.startswith((c,k))]
        loss=np.array([hdr[i].startswith(k) for i in keep])
        data={r[0]:(int(r[1]),np.array([float(r[i]) for i in keep])) for r in t if r[0] in ref}
    assert set(data)==set(ref)
    for name in list(ref)+['coding','retained_intron','all']:
        ids=[t for t in ref if name in (t,'all') or (name=='coding' and ref[t]=='protein_coding') or name==ref[t]]
        v=sum(data[t][1] for t in ids)
        def fold(use):
            y=np.log(v[use])
            return np.exp(y[loss[use]].mean()-y[~loss[use]].mean())
        stats=['NA']*3
        if min(v)>0:
            ii=np.arange(len(v))
            omit=[fold(ii!=i) for i in ii]
            stats=[fold(ii>=0),min(omit),max(omit)]
        rows.append([study,name,ref.get(name,'pooled'),data[name][0] if name in data else 'NA',v[~loss].mean(),v[loss].mean(),*stats])
save(Path(sys.argv[1])/'cycle57_isoforms.tsv','study id annotation length mean_ctrl mean_loss ratio omit_min omit_max',rows)
