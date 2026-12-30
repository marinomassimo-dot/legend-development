"""Public mouse metadata availability audit only. Requires the dated public ESummary response."""
import csv, json, re, sys
from pathlib import Path
src = Path(__file__).resolve().parent.parent/'gse158684_identity_it14_p1a_20261101/results/sra_experiment_status_esummary.tsv'
data = json.loads(Path(sys.argv[1]).read_bytes())['result']
with src.open() as f, open('p17_availability.tsv','w') as out:
    w = csv.writer(out,delimiter='\t',lineterminator='\n')
    w.writerow(['experiment','summary_uid','status','runs_metadata_nonempty'])
    rows = list(csv.reader(f,delimiter='\t'))
    assert len(rows)==len(set(data['uids']))==29
    for s,k,_ in rows:
        rec=data[k]
        assert s in rec['expxml']
        w.writerow([s,k,re.search('status="([^"]+)',rec['expxml'])[1],int(bool(rec['runs']))])
