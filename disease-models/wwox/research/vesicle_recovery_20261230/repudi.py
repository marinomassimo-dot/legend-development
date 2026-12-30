"""Recheck authors' normalized counts stratified by region and genotype. Argument folder containing File012 and File013 supplementary workbooks."""
import sys,zipfile,xml.etree.ElementTree as ET,re,csv,hashlib
from pathlib import Path
import numpy as np
from statistics import geometric_mean as gm
from balance import pairs,writer,run
wanted=set(g for pair in pairs for t in pair for g in t.split())
out=writer('repudi','file_region numerator denominator KO WT estimate omit_low omit_high')
raw=csv.writer(open('authors_inputs.tsv','w'),delimiter='\t',lineterminator='\n').writerow
raw('file row cell sample gene normalized'.split())
for N in [12,13]:
 p=next(Path(sys.argv[1]).rglob('*File0%d.xlsx'%N))
 assert hashlib.sha256(p.read_bytes()).hexdigest()=={12: 'fde8917f99c16b9353b5226e9b595fefdfd7236f8fe05c0555b70bdc528c8d0e', 13: 'aa56cc63d4b2888bbf47443fd4a313fb6f4f88392fb5fab57940832f8695e0d6'}[N]
 with zipfile.ZipFile(p) as f:
    txt=[''.join(z.itertext()) for z in ET.fromstring(f.read('xl/sharedStrings.xml'))]
    found={}
    for e,r in ET.iterparse(f.open('xl/worksheets/sheet1.xml')):
      if r.tag.endswith('}row'):
        fields={re.sub(r'\d','',c.get('r')):str(c.findtext('{*}v')) if c.get('t')!='s' else txt[int(c.findtext('{*}v'))] for c in r}
        if r.get('r')=='1':
            header={i:z for i,z in fields.items() if 'nrmlcount' in z.lower()}
            print(header)
        g=fields.get('B','').upper()
        if g in wanted:
            assert g not in found
            found[g]=np.array([float(fields[i]) for i in header])
            for i,z in header.items():raw([N,r.get('r'),i,z,g,fields[i]])
        r.clear()
 for name,pre,region in ([('hip_S','S-','hippo'),('cortex_S','S-','cortex')] if N==12 else [('hip_global','','hippo'),('hip_N','N-','hippo'),('hip_S','S-','hippo')]):
    k,c=[[i for i,z in enumerate(header.values()) if z.upper().startswith(tuple(pre+t for t in tags)) and region in z.lower()] for tags in [('KO',),('WT','CTRL','CRTL')]]
    if min(len(k),len(c))<2:print('check',name,k,c);continue
    if wanted-set(found):raise ValueError(wanted-set(found))
    run(out,str(N)+'_'+name,{g:t[k+c] for g,t in found.items()},np.arange(len(k+c))<len(k))
