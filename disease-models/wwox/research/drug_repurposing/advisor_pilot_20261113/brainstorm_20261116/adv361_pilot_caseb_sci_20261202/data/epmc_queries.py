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
 ("Q1_keto_window", f'{G} AND {KETO} AND {SZ} AND {W}'),
 ("Q2_fast_window", f'{G} AND {FAST} AND {SZ} AND {W}'),
 ("Q3_model_diet_window", f'{MODEL} AND (diet OR dietary OR ketogenic OR fasting OR glucose) AND {W}'),
 ("Q4_assay_window", f'{G} AND {ASSAY} AND {W}'),
 ("Q5_preprints_window", f'{G} AND {SZ} AND SRC:PPR AND {W}'),
 ("Q6_wwox_epilepsy_window", f'{G} AND {SZ} AND {W}'),
 ("Q7_wwox_metab_window", f'{G} AND (glucose OR ketone* OR fasting OR "caloric restriction" OR mTOR OR AMPK) AND {W}'),
 ("Q8_panel_window", f'(zebrafish OR drosophila OR mouse OR "epilepsy genes") AND {G} AND (ketogenic OR fasting OR "dietary restriction") AND {W}'),
 # instrument checks (D-18): same selectors without the date window
 ("C1_keto_alltime", f'{G} AND {KETO} AND {SZ}'),
 ("C2_fast_alltime", f'{G} AND {FAST} AND {SZ}'),
 ("C3_assay_alltime", f'{G} AND {ASSAY}'),
 ("C4_wwox_epilepsy_alltime", f'{G} AND {SZ}'),
 ("C5_ketodiet_wwox_alltime_bodytext", f'{G} AND ketogenic AND (epilep* OR seizure*)'),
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
