"""Recompute conditional constraints from reported summary values. No reconstructed sample data."""
import csv,math,hashlib,sys,zipfile
from pathlib import Path
from xml.etree import ElementTree as ET
from scipy.stats import t
from network import save
# Public supplemental table S1, DOI 10.1186/s13041-021-00842-2, CC BY 4.0.
a=Path(sys.argv[1])/'oct8.docx'
root=ET.fromstring(zipfile.ZipFile(a).read('word/document.xml'))
ns='{http://schemas.openxmlformats.org/wordprocessingml/2006/main}'
rows=[[''.join(e.text or '' for e in c.iter(ns+'t')) for c in r.iter(ns+'tc')] for r in root.iter(ns+'tr')]
assert rows[0][1:3]==['C8','C10']
table={r[0]:r[1:3] for r in rows[1:]}
print('Table S1',hashlib.sha256(a.read_bytes()).hexdigest())
# Molecular carbon labeling (percent), Fig 1 results. n=6. Means and SEM.
mcl={'Glutamine':[(28.5,.4),(35.,.8)],'GABA':[(7.9,.7),(6.4,.2)],'Glutamate':[(7.3,.2),(7.3,.3)]}
def bounds(a,e,b,f,n=6):
    # mean(A*B) - mean(A)*mean(B) = (n-1) * r * SEM(A) * SEM(B)
    # Pad the four summaries for rounding to the nearest 0.1.
    pad=(n-1)*(e+.05)*(f+.05)
    return [round(x/100,6) for x in (a*b,(a-.05)*(b-.05)-pad,(a+.05)*(b+.05)+pad)]
out=[]
for g in mcl:
    for j,s in enumerate(table[g]):
        a,e=[float(x) for x in s.split('±')]
        b,f=mcl[g][j]
        out.append([g,rows[0][j+1],a,e,b,f,*bounds(a,e,b,f)])
save('mcl_check','pool fuel mean_nmol_mg sem mcl_pct sem_pct product conditional_min conditional_max',out)
# Fig. 3h non-normalized alanine decarboxylation, mouse astrocyte Mpc2 preprint.
# Raw units are nmol / h / mg protein. Reconstructed Welch only, without individual data.
a,e,b,f,n=11.51,2.18,18.33,3.12,3
se=math.hypot(e,f)
df=se**4/((e**4+f**4)/(n-1))
width=t.ppf(.975,df)*se
save('alanine_check','ko_minus_wt se df welch_p interval_low interval_high',
     [[round(float(v),6) for v in (b-a,se,df,t.sf(abs((b-a)/se),df)*2,b-a-width,b-a+width)]])
