"""Download the public mouse annotation, checking its series before use."""
from pathlib import Path
import requests,sys,hashlib
file='gencode.vM21.annotation.gtf.gz'
url='https://ftp.ebi.ac.uk/pub/databases/gencode/Gencode_mouse/release_M21/'+file
p=Path(sys.argv[1])/file
if not p.exists():
    with requests.get(url,timeout=60,stream=True)as r:
        r.raise_for_status()
        data=bytearray()
        for buf in r.iter_content(2**19):
            data+=buf
            assert len(data)<42000000
        assert data[:2]==b'\x1f\x8b'
        p.write_bytes(data)
print(hashlib.sha256(p.read_bytes()).hexdigest()+'  '+file)
