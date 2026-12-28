"""Recompute the marker sensitivities, verify the tables and generate a qualitative identifiability control."""
import csv,math,hashlib,runpy
from pathlib import Path
root=Path(__file__).parent
assert hashlib.sha256((root/'PLAN.md').read_bytes()).hexdigest()==(root/'PLAN.sha256').read_text().split()[0]
runpy.run_path(str(root/'references.py'))
def get(table,**k):
 with (root/(table+'.tsv')).open() as f:
  rows=[r for r in csv.DictReader(f,delimiter='\t') if all(r[x]==str(y) for x,y in k.items())]
 assert len(rows)==1
 return rows[0]
for g,ratio in [(158681,.5205),(158682,.7153),(156243,1.0563)]:
 assert float(get('references',GSE=g,**{'class':'total'},target='Slc1a1',reference='N5')['fold'])==ratio
for gene,f in [('Slc1a1',.69807),('Gss',.39379)]:
 a=get('matched',gate='exc',gene=gene)
 assert float(a['fold'])==f and abs(float(a['kCPM'])/float(a['cCPM'])-f)<.00001
 assert float(get('conditional',gate='exc',readout=gene+'_depth')['omit_one_stratum_max'])<1
for pool,arm in [('ctrl','C'),('ko','K')]:
 a=get('joint',gate='exc',arm=arm)
 assert abs(float(a['observed_percent'])-100*float(get('conditional',gate='exc',readout='double_rate')[pool if pool=='ctrl' else 'KO']))<1e-8
 for gene in ['Anpep','Ggt1']:
  assert int(get('location',pool=pool,gate='vasc',gene=gene)['rawUMI'])/int(get('location',pool=pool,gate='all',gene=gene)['rawUMI'])>=.375
# Topology only. An input may supply new neuronal GSH if none of its required steps is fully blocked.
chain=['donor_synthesis','export','GGT','CysGly_cleavage','Cys_entry','GCL','GSS']
inputs={'astro_source':0,'external_GSH':2,'external_CysGly':3,'external_Cys_and_Gly':4,'neuronal_Cys':5,'neuronal_gammaGC':6}
with (root/'logic.tsv').open('w') as f:
 w=csv.writer(f,delimiter='\t',lineterminator='\n')
 w.writerow(['single_failed_function',*inputs])
 for i,label in enumerate(chain):
  w.writerow([label,*[int(j>i) for j in inputs.values()]])
print('All internal checks passed')
# Allow external GSH to reduce external cystine to cysteine independently of GGT and peptide cleavage.
with (root/'logic_exchange.tsv').open('w') as f:
 w=csv.writer(f,delimiter='\t',lineterminator='\n')
 w.writerow(['single_failed_function',*inputs])
 for i,label in enumerate(chain):
  w.writerow([label,*[int(j>i or (i in [2,3] and j<=2)) for j in inputs.values()]])
for group,expected in [('Syn',.3391),('progenitor',.43356),('global',.59123),('cortex',.79278)]:
 r=get('products',group=group,measure='complete')
 assert abs(float(r['fold'])-expected)<.00001 and float(r['omission_max'])<1
 assert get('identity',label='Gss-201')['exact_P51855']=='1'
 assert get('identity',label='Gss-203')['changes_reference_1based']=='delete:1-69'
for label,n in [('Gss-201',91),('Gss-203',21)]:
 assert int(get('windows',label=label,nt=75)['unique_within_gene'])==n
for panel in ['extended','gly','ox','buffer','use']:
 r=get('shuffle',panel=panel)
 assert abs(float(r['refined'])-float(get('state',match=panel)['fold']))<1e-6
 assert int(r['usable'])==2000
for km in [.012,.025]:
 v=float(get('atp',Km_mM=km,ATP_mM=.7,capacity_vs_ref=1)['relative_rate'])
 assert .982<v<.992
print('Gss state, coverage, product and energy checks passed')
