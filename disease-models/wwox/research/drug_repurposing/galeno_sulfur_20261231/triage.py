"""Public metadata only. Map aggregate BioStudies cross-hits to EPMC and GEO."""
from pathlib import Path
import csv
import json
import re
import sys
import time
from urllib.request import urlopen,Request
from urllib.parse import urlencode

base=Path(sys.argv[1])
rows=list(csv.DictReader((base/'discovery.tsv').open(),delimiter='\t'))
def get(url,args):
    time.sleep(1)
    with urlopen(Request(url+'?'+urlencode(args),headers={'User-Agent':'LEGEND-pharmacology-review/1.0'}),timeout=30) as f:
        return json.load(f)
studies=sorted(set(k for r in rows[5:8] for k in r['identifiers'].split('|')))
ids=[k[3:] for k in studies if k.startswith('S-EPMC')]
assert len(ids)==len(studies)-1
found={}
for i in range(0,len(ids),20):
    q=' OR '.join('PMCID:'+a for a in ids[i:i+20])
    d=get('https://www.ebi.ac.uk/europepmc/webservices/rest/search',dict(query=q,format='json',resultType='core',pageSize=100))
    for a in d['resultList']['result']:
        found[a.get('pmcid')]=a
with (base/'metadata.tsv').open('w',newline='') as f:
    w=csv.writer(f,delimiter='\t',lineterminator='\n')
    w.writerow(['identifier','epmc','wwox_term','compound_term','related_neural_terms'])
    for k in ids:
        a=found.get(k,{})
        s=a.get('title','')+' '+a.get('abstractText','')
        yes=[int(bool(re.search(p,s,re.I))) for p in (r'\b(wwox|woree)\b',r'creatine|sulforaphane|sulphoraphane|glutamyl.?cysteine',r'seizure|epilep|neuro|brain|axonal|GABA|cortical|glutathione|interneuron|astrocyt|hippocamp')]
        w.writerow([k,a.get('id','unresolved'),*yes])
        if yes[0] or yes[1] or yes[2]:
            print(k,*yes,a.get('title','')[:84],flush=True)
d=get('https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esummary.fcgi',dict(db='gds',retmode='json',id=','.join(str(200000000+int(a[3:])) for a in rows[0]['identifiers'].split('|'))))['result']
with (base/'gse.tsv').open('w',newline='') as f:
    w=csv.writer(f,delimiter='\t',lineterminator='\n')
    w.writerow(['accession','wwox_term','compound_term','neural_terms'])
    for k in d['uids']:
        a=d[k]
        s=a['title']+' '+a['summary']
        yes=[int(bool(re.search(p,s,re.I))) for p in (r'\b(wwox|woree)\b',r'creatine|sulforaphane|sulphoraphane|glucoraphanin|glutamyl.?cysteine',r'seizure|epilep|neuro|brain|axonal|GABA|cortical|organoid|astrocyt|hippocamp')]
        w.writerow([a['accession'],*yes])
        if yes[1] or yes[2]:
            print(a['accession'],*yes,a['title'][:76],flush=True)
