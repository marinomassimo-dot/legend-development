"""Fetch only the mouse and human reviewed protein feature references."""
import requests,sys,hashlib
from pathlib import Path
for k in ('A2ASZ8','Q6KCM7'):
    path=Path(sys.argv[1])/(k+'.json')
    if not path.exists():
        r=requests.get('https://rest.uniprot.org/uniprotkb/'+k+'.json',timeout=15)
        r.raise_for_status()
        assert r.json()['primaryAccession']==k
        path.write_bytes(r.content)
    print(hashlib.sha256(path.read_bytes()).hexdigest()+'  '+path.name)
