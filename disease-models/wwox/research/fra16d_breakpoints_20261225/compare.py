"""Public GRCh38 variant-level sensitivity analysis. Usage: python compare.py INPUT_DIR OUTPUT_DIR"""
from pathlib import Path
import sys,csv,io,zipfile,gzip,hashlib,json,xml.etree.ElementTree as ET
import numpy as np
import pyBigWig
src,out=map(Path,sys.argv[1:]);out.mkdir(exist_ok=True,parents=True)
def write(name,head,rows):
    with (out/(name+'.tsv')).open('w') as f:
        w=csv.writer(f,delimiter='\t',lineterminator='\n');w.writerow(head.split());w.writerows(rows)
def hashed(p):return hashlib.sha256(p.read_bytes()).hexdigest()
archive=src/'gkag1379_supplemental_files.zip'
assert hashed(archive)=='d12a89c3d81c8e6b5402f45e14145032c35d98404561bcf478c34f24374e32cf'
def sheets(tab):
    with zipfile.ZipFile(archive) as outer:
        z=zipfile.ZipFile(io.BytesIO(outer.read(next(x for x in outer.namelist() if x.startswith('Table S%d '%tab)))))
    sst=[''.join(s.itertext())for s in ET.fromstring(z.read('xl/sharedStrings.xml'))]
    for i,el in enumerate(ET.fromstring(z.read('xl/workbook.xml')).findall('.//{*}sheet'),1):
        if i==1:continue
        name=el.get('name')
        for _,r in ET.iterparse(z.open('xl/worksheets/sheet%d.xml'%i)):
            if not r.tag.endswith('}row'):continue
            rec={}
            for c in r:
                v=c.findtext('{*}v')
                if v:rec[c.get('r').rstrip('0123456789')]=sst[int(v)] if c.get('t')=='s' else v
            yield i,name,r.get('r'),rec
            r.clear()
# chr16 WWOX RefSeq, zero-based half-open
ex=list(zip([78099653,78108422,78109777,78114975,78164182,78386859,78424869,78432487,79211607],
            [78099885,78108487,78109835,78115154,78164289,78386948,78425055,78432752,79212667]))
lo,hi=ex[0][0],ex[-1][1]
rdc={};features=[]
for i,name,r,c in sheets(4):
    for a,b,d in ('ABC','FGH'):
        if c.get(a)=='chr16' and int(c[b])<hi and int(c[d])>lo:
            assert a=='A' and i not in rdc
            rdc[i]=(int(c[b]),int(c[d]));features.append(['RDC',name,r,c[b],c[d],c['D']])
assert len(rdc)==7
for i,name,r,c in sheets(2):
    if c.get('A')=='chr16' and int(c['B'])<hi and int(c['C'])>lo:
        features.append(['replication',name,r,c['B'],c['C'],c['D']])
write('domains','type sheet row start end label',features)
# One continuous forward hg19 block. Keep complex rearrangement outside the primary series.
def lift():
    for line in gzip.open(src/'chain.gz','rt'):
        f=line.split()
        if not f:continue
        if f[0]=='chain':
            active=f[2]==f[7]=='chr16' and f[4]==f[9]=='+'
            x,y=int(f[5]),int(f[10]);continue
        if active and x<=78179357 and x+int(f[0])>=78219143:yield y-x
        if len(f)==3:x+=int(f[0])+int(f[1]);y+=int(f[0])+int(f[2])
offset,=list(lift());assert offset==-33897
# Zero-based interbase boundaries, exact deleted span or outer boundaries only.
variants={'del177':(78331189,78508393,6,8),'delins54':(78368802,78422706,6,6),'del219':(78291860,78511176,6,8),
          'intronic13':(78337741,78351001,0,0),'complex40':(78179357+offset,78219143+offset,5,5)}
ranges={}
for key,(a,b,first,last) in variants.items():
    w=b-a
    if first:
        low=max(ex[first-2][1],ex[last-1][1]-w)
        high=min(ex[first-1][0],ex[last][0]-w)
    else:low,high=ex[4][1],ex[5][0]-w
    assert low<=a<=high
    ranges[key]=np.arange(low,high+1)
tests={**rdc,'WT_intersection':(max(rdc[i][0]for i in [2,3,4,7]),min(rdc[i][1]for i in [2,3,4,7])),
       'all_intersection':(max(v[0]for v in rdc.values()),min(v[1]for v in rdc.values()))}
domain=[]
for key,(a,b,*_) in variants.items():
    s=ranges[key]
    for label,(left,right) in tests.items():
        domain.append([key,label,int(left<=a<right),int(left<=b<right),len(s),np.count_nonzero((s>=left)&(s+b-a<right)),round(np.mean((s>=left)&(s+b-a<right)),6)])
write('placement','variant S4_sheet_or_test left_in right_in shifts both_in frac_both',domain)
near=[];scores=[];library=[];markers=[]
files=sorted(src.glob('GSM1018369*.bigWig'))
assert len(files)==4
for file in files:
    sid=file.name.split('_')[0]
    with pyBigWig.open(str(file))as bw:
        assert bw.chroms('chr16')==90338345
        data=bw.intervals('chr16',lo,hi);tot=bw.header()['sumData']
    v=np.zeros(hi-lo,dtype=np.int64)
    for x,y,z in data:
        assert z==int(z) and z>0
        v[max(0,x-lo):y-lo]=int(z)
    cs=np.r_[0,v.cumsum()];pos=np.flatnonzero(v)+lo
    library.append([sid,hashed(file),tot,len(pos),sum(v),round(1e6*sum(v)/tot,3)])
    for key,(a,b,*_) in variants.items():
        for end,t in [('left',a),('right',b)]:
            # Base centre vs interbase cut. Distance to adjacent base is 0.5 bp.
            d=np.abs(pos+0.5-t)
            near.append([key,sid,end,d.min(),pos[d.argmin()]+1])
        for h in (1000,5000,10000):
            def window(t):return cs[t-lo+h]-cs[t-lo-h]
            s=ranges[key];null=window(s)+window(s+b-a)
            assert min(s)-h>=lo and max(s)+b-a+h<=hi
            for k in (range(5) if key=='del177' else [0]):
                L,R=window(a+k),window(b+k);obs=L+R
                assert null[a+k-s[0]]==obs
                scores.append([key,k,sid,h,L,R,obs,round(null.mean(),4),round(obs/null.mean(),4) if null.mean() else 'NA',round((null>=obs).mean(),4)])
    for start in range(lo,hi,10000):
        end=min(start+10000,hi);markers.append([sid,start,end,cs[end-lo]-cs[start-lo]])
write('libraries','GSM sha256 track_mass locus_bases locus_mass locus_per_million',library)
write('windows','variant shift GSM half_bp left right sum matched_mean ratio fraction_ge',scores)
write('nearest','variant GSM end bp_to_center nearest_base_1based',near)
write('bins','GSM start0 end0 mass',markers)
# Sensitivity only. Local sequence composition is not equivalent to mappability.
import re
seq=json.loads((src/'cyto').read_text())['dna']
assert len(seq)==hi-lo and seq[78331189-lo:78331193-lo].upper()==seq[78508393-lo:78508397-lo].upper()=='ATTC'
ref=next(x for x in json.load(open(src/'RefSeq'))['ncbiRefSeq'] if x['name']=='NM_016373.4')
assert list(zip(*[[int(z)for z in ref[k].strip(',').split(',')]for k in ('exonStarts','exonEnds')]))==ex
masks=[np.r_[0,np.cumsum(np.fromiter((ch in letters for ch in seq),bool))] for letters in ['GCgc','acgt']]
check=[]
for key,(a,b,first,last) in variants.items():
    if not first or first!=6:continue
    for radius in (1000,5000):
        s=ranges[key];ok=np.ones(len(s),bool)
        for mask,tol in zip(masks,[.05,.10]):
            for x in (s,s+b-a):
                comp=(mask[x-lo+radius]-mask[x-lo-radius])/(2*radius)
                ok&=(np.abs(comp-comp[a-s[0]])<=tol+1e-10)
        keep=s[ok]
        for file in files:
            with pyBigWig.open(str(file)) as bw:
                u=np.nan_to_num(bw.values('chr16',lo,hi,numpy=True))
            cs=np.r_[0,u.astype(np.int64).cumsum()]
            def counts(x):return cs[x-lo+radius]-cs[x-lo-radius]
            values=counts(keep)+counts(keep+b-a);obs=counts(a)+counts(b)
            check.append([key,file.name.split('_')[0],radius,len(keep),obs,round(values.mean(),4),round(obs/values.mean(),4) if values.mean() else 'NA',round((values>=obs).mean(),4)])
write('sequence','variant GSM half_bp shifts sum matched_mean ratio fraction_ge',check)
# Right-boundary proximity, conditional on exon span. Count overlapping integer supports analytically.
a,b=ranges['del177']+177204,ranges['del219']+219316
cl=[]
for k in range(5):
    dist=78511176-(78508393+k)
    n=np.maximum(0,np.minimum(b[-1],a+dist)-np.maximum(b[0],a-dist)+1).sum()
    cl.append([k,dist,n,len(a)*len(b),round(n/(len(a)*len(b)),7)])
write('proximity','shift gap_bp pairs_within pairs_total fraction',cl)
# Post hoc: translate both right cuts jointly, preserving their distance and both exon patterns.
pairs=[]
for file in files:
    sid=file.name.split('_')[0]
    with pyBigWig.open(str(file)) as bw:
        signal=np.nan_to_num(bw.values('chr16',lo,hi,numpy=True))
    cum=np.r_[0,signal.astype(np.int64).cumsum()]
    for k in range(5):
        x,y=78508393+k,78511176
        sh=np.arange(max(a[0]-x,b[0]-y),min(a[-1]-x,b[-1]-y)+1)
        for h in (0,1000,5000,10000):
            def span(d):return cum[y+d-lo+h]-cum[x+d-lo-h]
            obs=span(0);alt=span(sh)
            pairs.append([sid,k,h,len(sh),obs,round(alt.mean(),4),round(obs/alt.mean(),4) if alt.mean() else 'NA',round((alt>=obs).mean(),4)])
write('shared','GSM shift padding_bp shifts mass matched_mean ratio fraction_ge',pairs)
