#!/usr/bin/env python3
"""ADV-682: METADATA-ONLY search of public repository index surfaces for polyamine (and acetylated polyamine) measurements in a WWOX perturbation or a neural/epilepsy comparator.
No file is downloaded; only the EBI Search (MetaboLights domain) JSON index responses and the MetaboLights study-metadata JSON are read. Submitter fields (names, e-mails) are not stored.
Usage: python3 -I ADV-682_search.py <out dir for raw responses>   (raw responses stay in scratch)"""
import sys, json, urllib.request, urllib.parse, os, time
OUT = sys.argv[1]; os.makedirs(OUT, exist_ok=True)
BASE = 'https://www.ebi.ac.uk/ebisearch/ws/rest/metabolights'
def ebi(q, size=100, fields='name,organism,tissue,disease,technology_type,instrument_platform,study_status,omics_type'):
    url = BASE + '?' + urllib.parse.urlencode({'query': q, 'format': 'json', 'size': size, 'fields': fields})
    for t in range(3):
        try:
            with urllib.request.urlopen(url, timeout=60) as r: return json.load(r)
        except Exception as e: time.sleep(2)
    return None
QUERIES = [
 ('Q01 WWOX (all fields)', 'wwox'),
 ('Q02 metabolite_name spermidine', 'metabolite_name:spermidine'),
 ('Q03 metabolite_name acetylspermidine (any form)', 'metabolite_name:acetylspermidine OR metabolite_name:"N1-acetylspermidine" OR metabolite_name:"N-acetylspermidine"'),
 ('Q04 metabolite_name spermine', 'metabolite_name:spermine'),
 ('Q05 metabolite_name putrescine', 'metabolite_name:putrescine'),
 ('Q06 polyamine (all fields)', 'polyamine OR polyamines'),
 ('Q07 epilepsy or seizure (all fields)', 'epilepsy OR epileptic OR seizure OR seizures'),
 ('Q08 spermidine AND epilepsy/seizure', 'metabolite_name:spermidine AND (epilepsy OR epileptic OR seizure OR seizures)'),
 ('Q09 any polyamine name AND epilepsy/seizure', '(metabolite_name:spermidine OR metabolite_name:spermine OR metabolite_name:putrescine OR metabolite_name:acetylspermidine) AND (epilepsy OR epileptic OR seizure OR seizures)'),
 ('Q10 any polyamine name AND brain-like tissue', '(metabolite_name:spermidine OR metabolite_name:spermine OR metabolite_name:putrescine OR metabolite_name:acetylspermidine) AND (brain OR hippocampus OR cortex OR neuron OR neurons OR cerebellum)'),
 ('Q11 MTBLS12344 AND spermidine in metabolite names', 'MTBLS12344 AND metabolite_name:spermidine'),
 ('Q12 MTBLS12344 AND any polyamine name', 'MTBLS12344 AND (metabolite_name:spermine OR metabolite_name:putrescine OR metabolite_name:acetylspermidine)'),
 ('Q13 MTBLS12344 AND lactate in metabolite names (control: does the field index this study?)', 'MTBLS12344 AND metabolite_name:lactate'),
 ('Q14 control: metabolite_name lactate (any study)', 'metabolite_name:lactate'),
]
res = {}
for name, q in QUERIES:
    d = ebi(q); 
    if d is None: print(f'{name}: UNREACHABLE'); res[name] = None; continue
    ents = d.get('entries', []); print(f"{name}: hitCount {d.get('hitCount')}, entries returned {len(ents)}")
    res[name] = {'query': q, 'hitCount': d.get('hitCount'), 'entries': [{'id': e['id'], **{k: (v[0] if isinstance(v, list) and v else v) for k, v in e.get('fields', {}).items() if k != 'name'}} for e in ents]}
json.dump(res, open(os.path.join(OUT, 'ebi_results.json'), 'w'))
