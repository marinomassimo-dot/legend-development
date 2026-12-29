from pathlib import Path
import xml.etree.ElementTree as ET,zipfile,sys,io,hashlib
def sheets(content):
 z=zipfile.ZipFile(io.BytesIO(content))
 get=lambda a:ET.fromstring(z.read('xl/'+a+'.xml'))
 s=[''.join(t.itertext())for t in get('sharedStrings')] if 'xl/sharedStrings.xml'in z.namelist()else []
 for j,a in enumerate(get('workbook').find('{*}sheets')):
  data={}
  with z.open('xl/worksheets/sheet'+str(j+1)+'.xml') as stream:
   for _,r in ET.iterparse(stream):
    if not r.tag.endswith('}row'):continue
    for c in r.findall('{*}c'):
     v=c.findtext('{*}v')
     if v!=None:data[c.get('r')]=s[int(v)] if c.get('t')=='s'else v
    r.clear()
  yield a.get('name'),data
