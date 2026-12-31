"""Public trial registry fields only. Snapshot dates travel with each record."""
import csv, sys
from pathlib import Path
from census import get
def extract(key):
    d=get('https://clinicaltrials.gov/api/v2/studies/'+key,{'format':'json'})
    p=d['protocolSection']
    assert p['identificationModule']['nctId']==key
    s=p['statusModule']; a=p['designModule']; e=p['eligibilityModule']
    endpoint=[(k,v) for k,items in p['outcomesModule'].items() for v in items if 'glutathione' in v['measure'].lower()]
    for group,v in endpoint:
        yield (key,s['lastUpdatePostDateStruct']['date'],s['overallStatus'],str(d['hasResults']),a['designInfo']['interventionModel'],a['designInfo']['maskingInfo']['masking'],a['enrollmentInfo']['type'],a['enrollmentInfo']['count'],e['minimumAge'],e['maximumAge'],group,'brain and blood' if all(m in v['measure'].lower() for m in ['brain','blood']) else 'brain' if 'brain' in v['measure'].lower() else 'blood' if 'blood' in v['measure'].lower() else 'other',v['timeFrame'])
if __name__=='__main__':
    folder=Path(sys.argv[1])
    with (folder/'records.tsv').open() as f:
        ids=[a['id'] for a in csv.DictReader(f,delimiter='\t') if a['set']=='GC']
    with (folder/'trials.tsv').open('x') as out:
        w=csv.writer(out,delimiter='\t',lineterminator='\n')
        w.writerow('NCT last_post status results design masking enrollment_type participants minimum maximum endpoint_group GSH_measure time'.split())
        for n in ids:w.writerows(extract(n))
