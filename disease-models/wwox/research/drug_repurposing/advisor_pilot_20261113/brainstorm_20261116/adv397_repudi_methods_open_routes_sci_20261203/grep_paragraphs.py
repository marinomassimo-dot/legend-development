import sys,re,xml.etree.ElementTree as ET
p=sys.argv[1]
t=ET.parse(p).getroot()
def txt(e): return re.sub(r'\s+',' ',''.join(e.itertext())).strip()
paras=[txt(x) for x in t.iter('p')]
pat=re.compile(sys.argv[2],re.I)
for i,s in enumerate(paras):
    if pat.search(s): print(f'[{i}]',s[:900]); print()
