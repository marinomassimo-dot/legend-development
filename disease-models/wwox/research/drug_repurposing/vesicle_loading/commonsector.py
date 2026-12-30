"""Does sector divergence persist after the undetected c subunit is removed?"""
from common import *
from panels import *
from collections import defaultdict
import sys,gzip
def fc(a,y):
    return np.mean(a[y])/np.mean(a[~y])
out=[]
def measure(region,t,y):
    for skip in ['none','Atp6v0c','Atp6v0b','both']:
        omit=['Atp6v0c','Atp6v0b'] if skip=='both' else [skip]
        v0=sum(t[g] for g in panels['v0'].split() if g not in omit)
        v1=sum(t[g] for g in panels['v1'].split())
        a=v0/v1
        e=np.array([fc(np.delete(a,i),np.delete(y,i)) for i in range(len(y))])
        out.append([region,skip,sum(~y),sum(y),fc(v0,y),fc(v1,y),fc(a,y),2**(np.log2(a[y]).mean()-np.log2(a[~y]).mean()),min(e),max(e)])
raw=defaultdict(lambda:defaultdict(dict))
for r in csv.DictReader(open('routes_measurements.tsv'),delimiter='\t'):
    raw[r['region']][r['gene']][r['library']]=float(r['value'])
for region,data in raw.items():
    samples=list(data['v0'])
    y=np.array(['KO' in s.upper() for s in samples])
    t={g:np.array([a[s] for s in samples]) for g,a in data.items()}
    measure(region,t,y)
with gzip.open(Path(sys.argv[1])/'deepening_downloads/gse215425/GSE215425_processed_data.csv.gz','rt') as f:
    it=csv.reader(f,delimiter='\t')
    labels=next(it)[2:]
    data={s[1]:np.array(s[2:],float) for s in it if s[1] in genes}
for region in ['PFC','HPC','CTX','CB']:
    idx=[i for i,n in enumerate(labels) if n.startswith(region+'_')]
    y=np.array(['P47T' in labels[i] for i in idx])
    measure('P47T_'+region,{g:a[idx]/sum(data[k][idx] for k in panels['sv'].split()) for g,a in data.items()},y)
save('commonsector.tsv','region omit control loss V0 V1 balance geometric omit_min omit_max',out)
