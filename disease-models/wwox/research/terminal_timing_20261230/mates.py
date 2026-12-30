"""Exploratory R2 follow-up in two selected public mouse libraries. No pooling with R1."""
from links import read,save
from pathlib import Path
from acquire import fetch
import hashlib,sys
base=Path(__file__).parent
def selection(d):
    x=read(d/'split.tsv')
    sel=[]
    for group in ('WT','P47T'):
        hits=[r for r in x if r['gene']=='Atp2b2'and r['group']==group and r['quality']=='n'and r['gsm']!='GSM6636878']
        sel.append(max(hits,key=lambda t:abs(float(t['standardized'])))['gsm'])
    assert sel==['GSM6636875','GSM6636880']
    return sel
def retrieve(folder,group):
    assert group in ('WT','P47T')
    assert hashlib.sha256((folder/'combined.tsv').read_bytes()).hexdigest()==(base/'second.sha256').read_text().split()[0]
    for m in read(base/'mapping.tsv'):
        if m['gsm'] in selection(base) and m['label']==group:
            for tag in ('first','second'):
                q=next(l for l in read(base/'public_hpc.tsv')if l['run_accession']==m[tag])
                fetch(q,folder,'both',mate=2)
if __name__=='__main__':retrieve(Path(sys.argv[1]).resolve(),sys.argv[2])
