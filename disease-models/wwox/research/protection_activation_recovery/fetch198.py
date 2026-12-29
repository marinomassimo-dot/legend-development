"""Fetch only published aggregate supplementary data. Python 3 + requests.
python3 fetch198.py CACHE. Use 198.sha256 for pinned replay.
"""
from pathlib import Path
import requests,sys,hashlib
from zipfile import ZipFile
from xml.etree import ElementTree as E
def fetch(d):
    d.mkdir(exist_ok=True,parents=True)
    for n in (3,4,5):
        suffix='elife-24241-fig'+str(n)+'-data1.xlsx'
        u='https://pmc-oa-opendata.s3.amazonaws.com/PMC5415357.1/'+suffix
        p=d/suffix
        if not p.exists():
            r=requests.get(u,timeout=24)
            r.raise_for_status()
            assert r.content[:2]==b'PK'
            p.write_bytes(r.content)
        with ZipFile(p)as z:
            sheets=[s.get('name')for s in E.fromstring(z.read('xl/workbook.xml')).iter()if s.tag.endswith('}sheet')]
            print(hashlib.sha256(p.read_bytes()).hexdigest(),suffix,sheets)
if __name__=='__main__':fetch(Path(sys.argv[1]))
