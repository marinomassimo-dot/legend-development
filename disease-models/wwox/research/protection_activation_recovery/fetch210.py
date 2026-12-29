"""Fetch only two public data files, never run archive code.
python3 fetch210.py CACHE
"""
from pathlib import Path
import requests,sys,hashlib
from zipfile import ZipFile
def run(folder):
    url='https://zenodo.org/api/records/22755004'
    r=requests.get(url,timeout=22);r.raise_for_status()
    obj=r.json();meta=obj['metadata']
    assert meta['license']['id']=='cc-by-4.0'
    print([x['name']for x in meta['creators']],meta['title'],meta.get('doi'))
    for f in obj['files']:
        name=f['key']
        if name not in ('Indiv_organoids.zip','all_fig_table_data_revision2.xlsx'):continue
        assert f['size']<8000000
        p=folder/name
        if not p.exists():
            r=requests.get(f['links']['self'],timeout=33);r.raise_for_status()
            assert len(r.content)==f['size']
            assert 'md5:'+hashlib.md5(r.content).hexdigest()==f['checksum']
            p.write_bytes(r.content)
        assert 'md5:'+hashlib.md5(p.read_bytes()).hexdigest()==f['checksum']
        print(hashlib.sha256(p.read_bytes()).hexdigest(),name)
        with ZipFile(p)as z:print(len(z.namelist()),z.namelist()[:3],sum(i.file_size for i in z.infolist()))
if __name__=='__main__':run(Path(sys.argv[1]))
