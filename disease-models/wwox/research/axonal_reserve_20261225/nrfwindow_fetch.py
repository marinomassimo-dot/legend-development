"""Public iPSC cortical spheroid bulk derivatives only."""
import gzip,csv,hashlib
from pathlib import Path
from urllib.request import urlopen
import sys

def files(root):
    root.mkdir(exist_ok=True,parents=True)
    def fetch(url):
        f=root/url.split('/')[-1]
        if not f.exists():
            with urlopen(url,timeout=60) as r:
                body=r.read(3_000_001)
                assert r.status==200 and len(body)<3_000_001
            gzip.decompress(body)
            f.write_bytes(body)
        print(hashlib.sha256(f.read_bytes()).hexdigest(),f.name,flush=True)
        return f
    series=fetch('https://ftp.ncbi.nlm.nih.gov/geo/series/GSE99nnn/GSE99951/matrix/GSE99951_series_matrix.txt.gz')
    with gzip.open(series,'rt') as f:
        meta={t[0]:t[1:] for t in csv.reader(f,delimiter='\t') if t}
    bulk=[url for title,url in zip(meta['!Sample_title'],meta['!Sample_supplementary_file_1'],strict=True) if '(bulk)' in title]
    assert len(bulk)==22 and all(u.startswith('ftp://ftp.ncbi.nlm.nih.gov/geo/samples/') and u.endswith('.csv.gz') for u in bulk)
    for u in bulk:
        fetch(u.replace('ftp://','https://'))

if __name__=='__main__':
    files(Path(sys.argv[1]))
