"""Source tables of Joglekar et al., mouse aggregates only. Run with cache path."""
from pathlib import Path
import gzip,sys,hashlib,requests
rev='f2e7efb285f6df0264ffcb3946553416e4f1986f'
root=f'https://raw.githubusercontent.com/noush-joglekar/biccn_tilgner_scisorseq/{rev}/data/'
def get(d,files):
    d.mkdir(exist_ok=True)
    for k in files:
        p=d/k.split('/')[-1]
        if not p.exists():
            r=requests.get(root+k,timeout=60)
            r.raise_for_status()
            assert r.content[:2]==b'\x1f\x8b' and len(r.content)<30000000
            p.write_bytes(r.content)
        print(hashlib.sha256(p.read_bytes()).hexdigest()+'  '+p.name)
files=['altExonUsage_devel_type.gz','altExonUsage_devel_subtype.gz','LR_annotTranscripts_byCT/barcodes.tsv.gz','LR_annotTranscripts_byCT/features.tsv.gz','LR_annotTranscripts_byCT/matrix.mtx.gz']
if __name__=='__main__':get(Path(sys.argv[1]),files)
