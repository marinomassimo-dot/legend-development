"""ADV-361 case B: independent Europe PMC query design (plain requests, generic client)."""
import json, sys, urllib.parse, urllib.request, time, datetime

OUT = sys.argv[1]
W = 'FIRST_PDATE:[2026-09-01 TO 2026-12-02]'
G = '(WWOX OR Wwox OR "WW domain-containing oxidoreductase" OR "WW domain containing oxidoreductase")'
SZ = '(seizure OR seizures OR epilep* OR convuls* OR "seizure threshold")'
FAST = '(fasting OR fasted OR "caloric restriction" OR "calorie restriction" OR "dietary restriction" OR "food restriction" OR "time-restricted" OR "intermittent fasting" OR "glucose restriction" OR "2-deoxyglucose")'
KETO = '(ketogenic OR ketone OR ketones OR "ketone body" OR "ketone bodies" OR "beta-hydroxybutyrate" OR "ketosis" OR "MCT diet" OR "modified Atkins")'
MODEL = '(Wwox OR "Wwox-null" OR "Wwox knockout" OR "Wwox-/-" OR "lde/lde" OR hypomorph* OR "WWOX-deficient" OR "WWOX knockdown")'
ASSAY = '(PTZ OR pentylenetetrazol* OR "seizure threshold" OR flurothyl OR kainate OR kainic OR pilocarpine OR "audiogenic" OR kindling OR "electroconvulsive")'
Q = [
 ("X1_wwox_fastingtype_noseizure_window", f'{G} AND ({FAST} OR {KETO}) AND {W}'),
 ("X2_wwox_dietther_window", f'{G} AND ("diet therapy" OR "dietary therapy" OR "ketogenic diet" OR "ketogenic therapy" OR "metabolic therapy") AND {W}'),
 ("X3_ppr_wwox_window", f'{G} AND SRC:PPR AND {W}'),
 ("X4_ppr_wwox_fast_keto_window", f'{G} AND ({FAST} OR {KETO}) AND SRC:PPR'),
 ("X5_wwox_fish_fly_window", f'{G} AND (zebrafish OR drosophila OR "C. elegans" OR "Danio") AND (seizure* OR epilep* OR "locomotor" OR "brain activity") AND {W}'),
 ("X6_wwox_mouse_seizure_window", f'(Wwox OR "WWOX-deficient" OR "Wwox-null") AND (mouse OR mice OR murine) AND (seizure* OR epilep* OR EEG OR electroenceph*) AND {W}'),
 ("X7_wwox_ketone_alltime", f'{G} AND {KETO}'),
 ("X8_wwox_fast_alltime", f'{G} AND {FAST}'),
]
res = {"date": datetime.datetime.utcnow().isoformat()+"Z", "queries": {}}
for name, q in Q:
    hits = []
    cursor = '*'
    total = None
    while True:
        url = 'https://www.ebi.ac.uk/europepmc/webservices/rest/search?' + urllib.parse.urlencode(
            {'query': q, 'format': 'json', 'pageSize': 100, 'resultType': 'lite', 'cursorMark': cursor})
        req = urllib.request.Request(url, headers={'User-Agent': 'research-client/1.0'})
        try:
            with urllib.request.urlopen(req, timeout=60) as r:
                d = json.load(r)
        except Exception as e:
            res["queries"][name] = {"query": q, "error": repr(e)}
            break
        total = d.get('hitCount')
        for x in d.get('resultList', {}).get('result', []):
            hits.append({k: x.get(k) for k in ('id', 'source', 'pmid', 'pmcid', 'doi', 'title', 'authorString', 'pubYear', 'firstPublicationDate', 'journalTitle', 'isOpenAccess', 'inEPMC')})
        nxt = d.get('nextCursorMark')
        if not nxt or nxt == cursor or len(hits) >= total or len(hits) >= 300:
            break
        cursor = nxt
        time.sleep(0.5)
    if name not in res["queries"]:
        res["queries"][name] = {"query": q, "hitCount": total, "n_listed": len(hits), "hits": hits}
    time.sleep(0.5)
json.dump(res, open(OUT, 'w'), indent=1)
for n, v in res["queries"].items():
    print(n, v.get("hitCount"), v.get("error", ""))
