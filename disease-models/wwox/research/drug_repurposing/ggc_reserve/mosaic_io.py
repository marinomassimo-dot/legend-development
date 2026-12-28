from pathlib import Path
import numpy as np,csv,hashlib,sys,json,struct,gzip,zlib,re,zipfile,xml.etree.ElementTree as ET
from collections import defaultdict
out=Path(__file__).parent
files=Path(sys.argv[1])
sources={}
def read(k):
 q=files/k
 b=q.read_bytes()
 sources[k]=hashlib.sha256(b).hexdigest()
 return b
def save(name,heads,a):
 with open(out/(name+'.tsv'),'w') as f:
  c=csv.writer(f,delimiter='\t',lineterminator='\n');c.writerow(heads.split());c.writerows(a)

m=json.loads(read('ucsc.json'))
def field(key):
 k=next(k for k in m['metaFields'] if k['name']==key)
 x=np.frombuffer(gzip.decompress(read(key+'.bin.gz')),dtype=k['arrType'].lower())
 assert len(x)==m['sampleCount']
 if 'valCounts' in k:
  v,n=zip(*k['valCounts'])
  assert list(np.bincount(x))==list(n)
  return x,v
 return x,None
import io
with zipfile.ZipFile(io.BytesIO(read('mouse_s3.xlsx'))) as z:
 strings=[''.join(t.itertext()) for t in ET.fromstring(z.read("xl/sharedStrings.xml"))]
 units={}
 for row in ET.fromstring(z.read("xl/worksheets/sheet1.xml")).findall('.//{*}row')[2:]:
  r={re.sub('[0-9]','',c.get('r')):strings[int(c.findtext('{*}v'))] if c.get('t')=='s' else c.findtext('{*}v') for c in row.findall('{*}c') if c.get('v') is not None or c.findtext('{*}v') is not None}
  if 'A' in r: units['mouse'+r['A']]=r['B']
