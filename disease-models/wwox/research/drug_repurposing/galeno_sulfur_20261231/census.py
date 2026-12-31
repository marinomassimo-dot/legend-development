"""Small public metadata screen. Preserve dated IDs and denominators, not abstracts.
Usage: python3 census.py /a/new/empty/cache/directory
Re-querying on another date can change the indexed backfile. Writes to that directory only.
"""
import csv, json, time, sys
from pathlib import Path
from datetime import datetime, timezone
from urllib.request import urlopen, Request
from urllib.parse import urlencode

SF='(sulforaphane OR sulphoraphane OR glucoraphanin OR "SFX-01" OR "SFX01")'
CR='(creatine OR phosphocreatine OR "creatine kinase")'
GC='("gamma-glutamylcysteine" OR "γ-glutamylcysteine" OR "gamma-glutamyl-cysteine" OR "gamma-L-glutamyl-L-cysteine" OR "γ-L-glutamyl-L-cysteine")'
W='(WWOX OR WOREE OR "Wwox-deficient" OR "WWOX-DEE")'
N='(neuron* OR astrocyt* OR brain OR hippocamp* OR epilep* OR seizure* OR cortical OR cortex OR cerebral OR GABA OR interneuron*)'
PC='(phosphocreatine OR "31P" OR "phosphorus spectroscopy" OR "creatine kinase")'
EPM={'PAIR':SF+' AND '+CR,'WWOX':W+' AND ('+SF+' OR '+CR+' OR '+GC+')','GC-neural':GC+' AND '+N+' AND (supplement* OR administered OR pretreatment OR exogenous OR oral OR electrophysiol* OR "gamma-glutamylcysteine treatment")','PCr-load':PC+' AND '+N+' AND creatine AND (supplement* OR loading) AND (activat* OR fatigue OR stimulat* OR children OR childhood OR pediatric OR paediatric)'}
CT={'PAIR':{'query.intr':SF+' AND (creatine OR phosphocreatine)'},'WWOX':{'query.cond':W,'query.intr':SF+' OR '+CR+' OR '+GC},'GC':{'query.intr':GC},'SF-epilepsy':{'query.intr':SF,'query.cond':'epilepsy OR seizure'},'Cr-epilepsy':{'query.intr':'creatine OR phosphocreatine','query.cond':'epilepsy OR seizure'}}
def get(url,args):
    for delay in (1,3,7):
        time.sleep(delay)
        try:
            with urlopen(Request(url+'?'+urlencode(args),headers={'User-Agent':'LEGEND-pharmacology-review/1.0'}),timeout=35) as f:
                return json.load(f)
        except Exception as e:
            failure=str(e)
    raise RuntimeError(failure)
def collect(db,name,query):
    if db=='EuropePMC':
        url='https://www.ebi.ac.uk/europepmc/webservices/rest/search'
        params={'query':'TITLE_ABS:('+query+') AND FIRST_PDATE:[1800-01-01 TO 2026-12-31]','pageSize':1000,'format':'json','resultType':'lite'}
        d=get(url,params)
        rows=[(a.get('source','')+':'+a['id'],a.get('doi',''),a.get('title','')) for a in d['resultList']['result']]
        return params['query'],d['hitCount'],rows
    url='https://clinicaltrials.gov/api/v2/studies'
    d=get(url,dict(query,countTotal='true',pageSize=1000,fields='NCTId,BriefTitle,OverallStatus,HasResults'))
    rows=[]
    for a in d['studies']:
        b=a['protocolSection']['identificationModule']
        rows.append((b['nctId'],str(a.get('hasResults','')),b['briefTitle']))
    return json.dumps(query,sort_keys=True),d['totalCount'],rows
def main(out):
    out.mkdir(parents=True,exist_ok=True)
    with (out/'search.tsv').open('x') as out1,(out/'records.tsv').open('x') as out2:
        s=csv.writer(out1,delimiter='\t',lineterminator='\n'); r=csv.writer(out2,delimiter='\t',lineterminator='\n')
        s.writerow(['database','set','retrieved_utc','total','returned','query'])
        r.writerow(['database','set','id','doi_or_has_results','title'])
        for db,queries in [('EuropePMC',EPM),('ClinicalTrials.gov',CT)]:
            for name,q in queries.items():
                stamp=datetime.now(timezone.utc).isoformat(timespec='seconds')
                try:
                    query,count,rows=collect(db,name,q)
                except RuntimeError as err:
                    print(db,name,err,flush=True)
                    s.writerow([db,name,stamp,'blocked',0,str(q)])
                    continue
                print(db,name,count,len(rows),flush=True)
                s.writerow([db,name,stamp,count,len(rows),query])
                for i,d,t in sorted(rows):
                    r.writerow([db,name,i,d,' '.join(t.split())])
                out1.flush();out2.flush()
if __name__=='__main__':main(Path(sys.argv[1]))
