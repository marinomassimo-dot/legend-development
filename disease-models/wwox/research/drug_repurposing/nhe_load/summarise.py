from pathlib import Path
import csv,numpy as np
P=Path(__file__).parent
rows=list(csv.DictReader((P/'support.tsv').open(),delimiter='\t'))
with (P/'phase.tsv').open('w') as stream:
 w=csv.writer(stream,delimiter='\t',lineterminator='\n')
 w.writerow('gate adjustment contrast defined lower higher minimum median maximum'.split())
 for gate in ('full','clean','wide'):
    for adj in ('plain','plex'):
        for key in ('NHE','detect','NHE_A2','A2','NHE_E2','NHE_E1','NHE_NBC','max_shareC','max_shareL'):
            z=np.array([float(x[key]) for x in rows if x['method'].startswith('phase_') and x['gate']==gate and x['method'].endswith(adj)])
            assert len(z)==32
            z=z[np.isfinite(z)]
            w.writerow([gate,adj,key,len(z),sum(z<1),sum(z>1),min(z),round(np.median(z),5),max(z)])
