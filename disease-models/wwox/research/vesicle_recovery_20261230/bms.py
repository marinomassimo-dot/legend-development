"""Audit Bonnycastle et al. source workbook without assuming a match between independent panels."""
import sys,zipfile,xml.etree.ElementTree as ET,re,numpy as np,csv,hashlib
from pathlib import Path
src=Path(sys.argv[1])
assert hashlib.sha256(src.read_bytes()).hexdigest()=='eb4a6b1df3786fcb1e92bf2e64f3d94616dbf3af5df91d5762da1861a489c9c7'
z=zipfile.ZipFile(src)
ss=[''.join(t.itertext()) for t in ET.fromstring(z.read('xl/sharedStrings.xml'))]
def c(j):
 f=ET.fromstring(z.read('xl/worksheets/sheet%d.xml'%j))
 return {c.get('r'):ss[int(c.findtext('{*}v'))] if c.get('t')=='s' else float(c.findtext('{*}v')) for c in f.findall('.//{*}c') if c.findtext('{*}v') is not None}
def col(i):return (col((i-1)//26) if i>26 else '')+chr(65+(i-1)%26)
def row(sheet,i,j,n):return [sheet[col(h)+str(i)] for h in range(j,j+n)]
def series(sheet,label,i,n):return np.array([sheet[label+str(j)] for j in range(i,i+n)])
def write(name,header):
 w=csv.writer(open(name+'.tsv','w'),delimiter='\t',lineterminator='\n').writerow
 w(header.split());return w
def stat(x):
 return [len(x),*np.round([x.mean(),x.std(ddof=1)/np.sqrt(len(x)),np.median(x)],6)]
w=write('optical','panel source n mean sem median trace_n matching_rows_s negative_tails')
r=write('recovery','context source n start end AUC_mean_over_time last_mean half_time_of_mean_from52s')
a=c(7)
groups=[]
for panel,R,N,V,C in [('OE',5,[14,11,10],'AM AN AO','C Q AB'),('allele',69,[19,15,16,15],'AQ AR AS AT','C V AK BA')]:
    time=series(a,'B',R,60 if R==5 else 48)
    data=np.array([row(a,i,3,sum(N)) for i in range(R,R+len(time))])
    s=0
    for name,n,H in zip(V.split(),N,C.split()):
        y=series(a,name,5,n)
        block=data[:,s:s+n]
        hits=[str(int(time[i])) for i,x in enumerate(block) if np.array_equal(np.sort(x),np.sort(y))]
        assert len(hits)==1
        w([panel,a[H+str(R-1)],*stat(y),block.shape[1],hits[0],sum(y<0)])
        if panel=='allele':groups.append(y)
        s+=n
        for start,end in ((52,168),(52,188),(80,168)):
            pick=(time>=start)&(time<=end)
            t=time[pick]
            mean=block[pick].mean(axis=1)
            assert mean[0]>0
            auc=np.trapezoid(mean,t)/(end-start)
            half=t[np.where(mean<=0.5)[0][0]]-52 if np.any(mean<=0.5) else np.nan
            r([panel,name,n,start,end,round(auc,6),round(mean[-1],6),half if start==52 else 'NA'])
for name,n in zip('AV AW AX AY'.split(),[19,15,16,15]):
 y=series(a,name,5,n)
 w(['peak_NH4Cl',a[name+'4'],*stat(y),'-','-',sum(y<0)])
# A transcribed group count in the legend does not establish a new label for the sheet.
assert max(float(v) for k,v in a.items() if re.fullmatch('B[0-9]+',k) and int(k[1:])>=69 and isinstance(v,float))==188
b=c(8)
h=write('evoked','panel group stimulus n mean sem median')
for label,start,n in [('wt_vehicle',3,13),('wt_BMS',7,11),('mut_vehicle',12,13),('mut_BMS',16,13)]:
 for j in range(start,start+4):
    v=-series(b,col(j),5,n)
    h(['isolated_magnitude_pA',label,int(b[col(j)+'4']),*stat(v)])
u=[]
for label,start,n in [('wt_vehicle',22,5),('wt_BMS',28,6),('mut_vehicle',35,5),('mut_BMS',41,7)]:
    matrix=np.array([row(b,i,3,15) for i in range(start,start+n)])
    assert np.allclose(matrix[:,0],1)
    for k,j in enumerate(row(b,21,3,15)):
        h(['train_ratio',label,int(j),*stat(matrix[:,k])])
    u.append(matrix)
# Tipping value conditional on group mean first amplitudes and ignoring covariance.
t=write('scale','pulse observed_ratio_vehicle observed_ratio_BMS first_BMS_over_vehicle_to_break_even')
for j,v,x in zip(row(b,21,3,15),u[2].mean(0),u[3].mean(0)):
 t([int(j),*np.round([v,x,v/x],6)])
