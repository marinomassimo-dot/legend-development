"""Public metadata only. Query boundaries for a paired recording, no interpretation of access errors."""
import datetime,requests,csv,sys
from pathlib import Path
targets=[
 ('DANDI','https://api.dandiarchive.org/api/dandisets/',{'search':'WWOX','page_size':100}),
 ('Zenodo','https://zenodo.org/api/records',{'q':'title:WWOX','size':25}),
 ('DataCite','https://api.datacite.org/dois',{'query':'titles.title:WWOX AND types.resourceTypeGeneral:Dataset','page[size]':25,'page[number]':1,'fields[dois]':'titles'}),
 ('EuropePMC','https://www.ebi.ac.uk/europepmc/webservices/rest/search',{'query':'TITLE_ABS:WWOX AND (TITLE_ABS:interneuron* OR TITLE_ABS:GABA* OR TITLE_ABS:electrophysiolog* OR TITLE_ABS:patch-clamp OR TITLE_ABS:synaptic)','format':'json','pageSize':250})]
def check(name,url,q):
    stamp=datetime.datetime.now(datetime.timezone.utc).isoformat(timespec='seconds')
    r=requests.get(url,params=q,timeout=55)
    info=[stamp,name,r.url,r.status_code]
    if not r.ok:return info+['NA','NA','NA']
    d=r.json()
    if name=='DANDI':
        n=d['count']
        a=[(t.get('identifier'),t.get('most_recent_published_version') or t.get('draft_version',{})) for t in d['results']]
        x=[(k,v.get('name','')) for k,v in a if v]
    if name=='DataCite':
        n=d['meta']['total']
        x=[(t['id'],t['attributes']['titles'][0]['title']) for t in d['data']]
        while len(x)<n and len(x)<100:
            q=dict(q)
            q['page[number]']+=1
            resp=requests.get(url,params=q,timeout=55)
            resp.raise_for_status()
            other=resp.json()['data']
            if not other:break
            x.extend((t['id'],t['attributes']['titles'][0]['title']) for t in other)
        assert len(set(k for k,_ in x))==len(x)
    if name=='EuropePMC':
        n=d['hitCount']
        x=[(t.get('pmid',t.get('doi','NA')),t.get('title','')) for t in d['resultList']['result']]
    if name=='Zenodo':
        n=d['hits']['total']
        x=[(t['id'],t['metadata']['title']) for t in d['hits']['hits']]
    keywords='wwox woree epilep inhibitory electrophysiolog'.split()
    ids=[k for k,t in x if any(a in t.lower() for a in keywords)]
    if name in ('Zenodo','DataCite'):
        print(*sorted(set(t[:92] for _,t in x)),sep='\n',flush=True)
    return info+[n,len(x),','.join(map(str,ids)) or 'none']
if __name__=='__main__':
    with Path(sys.argv[1]).open('w') as f:
        w=csv.writer(f,delimiter='\t',lineterminator='\n').writerow
        w('utc database query status hits scanned keyword_title_identifiers'.split())
        for arg in targets:
            try:row=check(*arg)
            except Exception as e:
                print(arg[0],type(e).__name__);continue
            print(row[1],row[3:6],flush=True);w(row)
