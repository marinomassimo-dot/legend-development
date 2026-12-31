"""Public accession reconnaissance. No study results inferred from text queries."""
import csv
import json
from urllib.request import urlopen,Request
from urllib.parse import urlencode
from pathlib import Path
import sys
import time

out = Path(sys.argv[1])
out.mkdir(exist_ok=True,parents=True)
targets = ['WWOX','WWOX AND sulforaphane','WWOX AND creatine','WWOX AND "gamma-glutamylcysteine"']
with (out/'discovery.tsv').open('w',newline='') as f:
    w=csv.writer(f,delimiter='\t',lineterminator='\n')
    w.writerow(['database','query','hit_count','returned','identifiers'])
    for db,url in [('GEO','https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi'),
                   ('BioStudies','https://www.ebi.ac.uk/biostudies/api/v1/search'),
                   ('EuropePMC','https://www.ebi.ac.uk/europepmc/webservices/rest/search')]:
        for q in targets:
            if db=='GEO':
                query=f'({q}) AND gse[ETYP]'
                args=dict(db='gds',retmode='json',term=query,retmax=300)
            elif db=='EuropePMC':
                query=' AND '.join('TITLE_ABS:('+x+')' for x in q.split(' AND '))+' AND FIRST_PDATE:[1800-01-01 TO 2026-12-31]'
                args=dict(query=query,format='json',pageSize=300)
            else:
                query=q
                args=dict(query=q,pageSize=300)
            try:
                time.sleep(1)
                with urlopen(Request(url+'?'+urlencode(args),headers={'User-Agent':'LEGEND-pharmacology-review/1.0'}),timeout=15) as response:
                    d=json.load(response)
                if db=='GEO':
                    e=d['esearchresult']
                    if e.get('errorlist',{}).get('phrasesnotfound'):
                        raise ValueError('term not indexed')
                    raw=e['idlist']
                    ids=['GSE'+str(int(x)-200000000) if x.startswith('200') else x for x in raw]
                    n=e['count']
                elif db=='EuropePMC':
                    ids=[x['source']+':'+x['id'] for x in d['resultList']['result']]
                    n=d['hitCount']
                else:
                    n=d['totalHits']
                    ids=[str(x['accession']) for x in d['hits']]
                w.writerow([db,query,n,len(ids),'|'.join(ids) if ids else 'none'])
                print(db,q,n,ids[:4],flush=True)
            except Exception as e:
                print(db,q,str(e)[:110],flush=True)
                w.writerow([db,query,'NA','NA','unavailable'])
            f.flush()
