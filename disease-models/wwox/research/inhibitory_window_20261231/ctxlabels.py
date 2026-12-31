"""Reconcile region, public mouse titles and ENA accessions before computing."""
from pathlib import Path
import sys,re,requests,csv,time
from bulk import save
raw,out=map(Path,sys.argv[1:3])
with (raw/'p47.tsv').open()as f:
    rows=[r for r in csv.DictReader(f,delimiter='\t') if r['sample_title'].startswith('CTX_')]
gsms=re.findall('!Series_sample_id = (GSM[0-9]+)',(raw/'p47.soft').read_text())
assert len(rows)==20 and len(gsms)==37
meta=[]
for g in gsms:
    for trial in range(3):
        try:
            r=requests.get('https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi',params=dict(acc=g,targ='self',form='text',view='full'),timeout=30)
            r.raise_for_status()
            name=re.search('!Sample_title = (.*)',r.text)[1].strip()
            srx=re.search(r'SRA: .*?term=(SRX\d+)',r.text)[1]
            time.sleep(.65)
            break
        except (requests.RequestException,TypeError):
            if trial==2:raise
            time.sleep(3)
    z=[t for t in rows if t['experiment_accession']==srx]
    if not z and not name.startswith('CTX_'):continue
    print(g,name,srx,len(z))
    assert len(z)==2 and all(r['sample_title']==name for r in z)
    z.sort(key=lambda t:t['run_accession'])
    meta.append([g,srx,name[4:].split('/')[0],name.split('_')[-1][0],*[r['run_accession']for r in z],*[r['read_count']for r in z]])
assert len({r[1] for r in meta})==len(meta)==10
save(out/'ctxmap.tsv','gsm srx label sex_label first second reads1 reads2',meta)
save(out/'public_ctx.tsv',' '.join(rows[0]),[list(r.values())for r in sorted(rows,key=lambda t:t['run_accession'])])
