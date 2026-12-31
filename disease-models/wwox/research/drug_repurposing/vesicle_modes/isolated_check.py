"""Reconcile public sample labels in deposited fusion-assay summary vs archive."""
from tools_vt import *
from slice_check import read
import os,collections,contextlib,re,zipfile
import isolated_source as source
def audit(path):
    with contextlib.chdir(path):
        checks=source.fetch()
        z=zipfile.ZipFile(source.Source())
    groups=collections.defaultdict(dict)
    for f in z.infolist():
        part=f.filename.split('/')
        if len(part)<4:continue
        film=part[3].split('_')[0].split('.')[0]
        if not film.startswith('film'):continue
        film=film.lower()
        info=groups[part[1]].setdefault((part[2],film),[0,None,None])
        if f.filename.endswith('.txt'):info[0]+=1
        if f.filename.endswith('.tif'):info[1]=(f.file_size,f.CRC)
        if f.filename.endswith('.smm'):info[2]=(f.file_size,f.CRC)
    z.close()
    r=next(iter(read(path/'assay52563.xlsx',[1])))[1]
    obs=[];delta=[];dups=[]
    for i,letters in enumerate(('JKL','GHI','DEF','ABC')):
        arm=['500 uM Calcium','250 uM Calcium','50 uM Calcium','500 uM Magnesium'][i]
        a,b,c=letters
        x={}
        for j in range(6,70):
            if a+str(j) in r:date=str(int(r[a+str(j)])).zfill(8)
            if b+str(j) in r:
                film=r[b+str(j)].replace('fillm','film')
                assert (date,film) not in x
                x[date,film]=r.get(c+str(j))
        items=groups[arm]
        obs.append([arm,int(r['N'+str(i+5)]),int(r['P'+str(i+5)]),len(x),sum(v is not None for v in x.values()),int(sum(v or 0 for v in x.values())),sum(k[1]!=None for k in items.values()),sum(v[0]>0 for v in items.values()),sum(v[0]for v in items.values())])
        for k in sorted(x.keys()|items.keys()):
            v=items.get(k,[None,None,None])
            if x.get(k)!=v[0] or k not in items or k not in x:delta.append([arm,*k,x.get(k),v[0],int(v[1]!=None)])
    a,b=groups['500 uM Calcium'],groups['500 uM Magnesium']
    for k in sorted(a.keys()&b.keys()):
        u,v=a[k],b[k]
        if u[1] and u[1]==v[1]:
            x,y=[next((n,h) for arm,m,n,h in checks if arm==label and m==k[1]) for label in ('500 uM Calcium','500 uM Magnesium')]
            assert x==y and k[0]=='03102023'
            dups.append([*k,*x,int(u[2]==v[2]and u[2]!=None),u[1][0]])
    write('isolated_labels','arm summaryN summaryROI listedN withROI sumROI movies traceGroups traces',obs)
    write('isolated_overlap','date film matchedRows bothGroupDigests SMMsizeCRCmatches TIFFsizeAlsoMatchingCRC',dups)
    write('isolated_delta','arm date film listed countText movie',delta)
if __name__=='__main__':audit(Path(sys.argv[1]))
