"""Small published data-table reader for the eLife supplements.
python3 reader198.py CACHE
"""
from fetch198 import *
import re
def tables(d,manifest='198.sha256'):
    for line in (Path(__file__).parent/manifest).read_text().splitlines():
        sha,name=line.split()
        p=d/name
        assert hashlib.sha256(p.read_bytes()).hexdigest()==sha
        with ZipFile(p)as z:
            sheets=[s.get('name')for s in E.fromstring(z.read('xl/workbook.xml')).iter()if s.tag.endswith('}sheet')]
            ss=[''.join(k.itertext())for k in E.fromstring(z.read('xl/sharedStrings.xml'))]
            for i,n in enumerate(sheets,1):
                rows={}
                for c in E.fromstring(z.read('xl/worksheets/sheet%d.xml'%i)).iterfind('.//{*}c'):
                    v=c.findtext('{*}v')
                    if v is None or v=='':continue
                    col,r=re.match('([A-Z]+)([0-9]+)',c.get('r')).groups()
                    rows.setdefault(int(r),{})[col]=ss[int(v)] if c.get('t')=='s' else float(v) if c.get('t')in [None,'n']else v
                yield n,rows
if __name__=='__main__':
    for n,r in tables(Path(sys.argv[1])):
        print(n,len(r),' '.join(str(i)+' '+str(list(v.values())[:5])[:77]for i,v in list(r.items())[:2]))
