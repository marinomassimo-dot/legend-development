"""Only the published published PCCB organoid source data. python3 fetch208.py CACHE"""
from pathlib import Path
import sys,requests,hashlib
from zipfile import ZipFile
from xml.etree import ElementTree as E
def run(d):
    n='41467_2023_40861_MOESM9_ESM.xlsx'
    p=d/n
    if not p.exists():
        r=requests.get('https://pmc-oa-opendata.s3.amazonaws.com/PMC10449845.1/'+n,timeout=40)
        r.raise_for_status()
        assert r.content[:2]==b'PK'
        p.write_bytes(r.content)
    print(hashlib.sha256(p.read_bytes()).hexdigest(),n)
    with ZipFile(p)as z:
        sheets=[s.get('name')for s in E.fromstring(z.read('xl/workbook.xml')).iter()if s.tag.endswith('}sheet')]
        print(sheets,p.stat().st_size,sum(a.file_size for a in z.infolist()))
if __name__=='__main__':run(Path(sys.argv[1]))
