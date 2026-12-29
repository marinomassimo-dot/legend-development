"""Ro et al. PMID 43106601. Parse the supplementary table, no model interpolation."""
import csv,sys,hashlib,subprocess,urllib.request as req,statistics as st
from pathlib import Path
src=Path(sys.argv[1] if len(sys.argv)>1 else '.')/'kinetics.pdf'
url='https://pmc-oa-opendata.s3.amazonaws.com/PMC13816315.1/44386_2026_94_MOESM1_ESM.pdf'
b=src.read_bytes() if src.exists()else req.urlopen(url,timeout=60).read()
print(hashlib.sha256(b).hexdigest())
txt=subprocess.run(['pdftotext','-layout','-','-'],input=b,stdout=subprocess.PIPE,check=True).stdout.decode()
lines=txt.split('Supplementary data')[-1].split('NAD (uM)')[-1].strip().splitlines()
labels=list(map(float,lines[0].split()))
M={}
for l in lines[1:]:
    if len(l.split())!=17:continue
    a,*vs=map(float,l.split())
    M[a]=dict(zip(labels,vs))
assert len(M)==16 and list(M)==labels and M[15][125]==8.46 and M[43.3][360]==16.6
def emit(name,header,rows):
    with open(name+'.tsv','w') as f:
        writer=csv.writer(f,delimiter='\t',lineterminator='\n')
        writer.writerow(header.split())
        for row in rows:writer.writerow([round(x,6)if type(x)==float else x for x in row])
# Compare adjacent measured transitions, no target concentration assumed.
out=[]
for low,high in [(0,3000),(8,612),(15,360),(43,360)]:
    steps=[x for x in sorted(M) if low<=x<=high and x>0]
    for axis in ['fixed_NMN','both_rise']:
        for adj in ['RFU/s','minus_row_zero_NAD','divided_by_NAD']:
            values=[]
            for m in steps:
                for n,n2 in zip(steps,steps[1:]):
                    if axis=='both_rise' and m!=n:continue
                    m2=n2 if axis=='both_rise' else m
                    def f(a,b):
                        x=M[a][b]
                        if adj=='minus_row_zero_NAD':return x-M[a][0]
                        if adj=='divided_by_NAD':return x/b
                        return x
                    values.append(f(m2,n2)-f(m,n))
            out.append([low,high,axis,adj,len(values),sum(v>0 for v in values),sum(v==0 for v in values),sum(v<0 for v in values)])
emit('kinetic_checks','lo_uM hi_uM comparison metric adjacent_pairs up equal down',out)
pairs=[(15,125,43.3,360),(25.5,25.5,125,125),(43.3,15,43.3,43.3),(43.3,43.3,43.3,360),(43.3,125,43.3,212),(15,43.3,15,125)]
emit('kinetic_pairs','NMN1 NAD1 NMN2 NAD2 ratio1 ratio2 v1 v2 vFold substrateNormFold',([a,b,c,d,a/b,c/d,M[a][b],M[c][d],M[c][d]/M[a][b],M[c][d]*b/(M[a][b]*d)]for a,b,c,d in pairs))
