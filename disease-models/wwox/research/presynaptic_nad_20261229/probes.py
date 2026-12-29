"""Recalculate selectivity and morphological outcomes from public Datasets S1 and S2, PMID 35994671."""
from pathlib import Path
import sys,hashlib,csv,statistics as st,urllib.request as req
from sheet import sheets
cache=Path(sys.argv[1])if len(sys.argv)>1 else Path('.')
def sources(i):
    f=cache/('sd%d.xlsx'%i)
    u='https://pmc-oa-opendata.s3.amazonaws.com/PMC9436332.1/pnas.2208457119.sd0%d.xlsx'%i
    b=f.read_bytes() if f.exists()else req.urlopen(u,timeout=60).read()
    assert hashlib.sha256(b).hexdigest()==['','5e0bcb82b3af977812b8c62fb79f2daf68e5a9bb1b94377e777344a740805671','10b6de2d3852f6dcd12b1689ccd628301da6ea0539f4fcf14b0ff3afb585b1fd'][i]
    yield from sheets(b)
def emit(name,header,rows):
    with open(name+'.tsv','w')as f:
        writer=csv.writer(f,delimiter='\t',lineterminator='\n')
        writer.writerow(header.split())
        for row in rows:
            values=[round(x,5) if type(x)==float else x for x in row]
            if values[-1] in (None,''): values[-1]='NA'
            writer.writerow(values)
def vals(cols,r,d):return [float(d[c+str(r)]) for c in cols]
names=['vehicle','challenge','WX-02-37+challenge','WX-02-37','WX-02-17+challenge','WX-02-17','MY-9B+challenge','MY-9B','MY-9A+challenge','MY-9A']
d=list(sources(2))[1][1]
result=[]
for r in range(4,8):
    for n,cols in zip(names,['BCD','EFG','HIJ','KLM','NOP','QRS','TUV','WXY',['Z','AA','AB'],['AC','AD','AE']]):
        x=vals(cols,r,d)
        result.append([d['A'+str(r)],n,len(x),st.mean(x),st.stdev(x),min(x),max(x)])
emit('degeneration','hours group n_experiments mean_pct sd min max',result)
D=[]
for j,(name,d)in enumerate(sources(1)):
    if j>3:break
    print(name,d['J5'])
    assert d['J5'].startswith(('MY-9B','WX-02-37'))
    t={}
    for k in d:
        if not k.startswith('A') or not k[1:].isdigit() or int(k[1:])<6:continue
        row=k[1:]
        try:
            active=vals('JK',row,d)
            inactive=vals('HI',row,d)
        except (ValueError,KeyError):continue
        key=(d['C'+row].strip(),d['B'+row].strip())
        t.setdefault(key,[]).append((d[k].strip(),active,inactive,int(row)))
    D.append(t)
    print(len(t),sum(len(x)>1 for x in t.values()))
panel=set('SARM1 KEAP1 NCAPD3 NMNAT1 NMNAT2 NMNAT3 NAMPT NMRK1 NMRK2 NAPRT NADSYN1 PARP1 PARP2 CD38 VAMP2 DLK MAP3K12 MAP3K13 SYN1 SNAP25 STMN2 TYMS DCTN4'.split())
res=[];panelrows=[]
for j,t in enumerate(D):
    for k,x in t.items():
        for g,a,b,i in x:
            if g in panel:panelrows.append([j+1,i,g,*k,st.mean(a),st.mean(b),min(a),max(b)])
emit('selectivity_panel','sheet row gene accession site active_mean control_mean active_min control_max',panelrows)
for id,idx in [('S1A',[0,1]),('S1B',[2,3]),('all',[0,1,2,3])]:
    common=set.intersection(*(set(D[j]) for j in idx))
    unique={k for k in common if all(len(D[j][k])==1 for j in idx)}
    for t in (50,66,75,80):
        for metric in ('mean','worst_replicate'):
            def hit(j,k):
                _,a,b,i=D[j][k][0]
                return (st.mean(a)>t and st.mean(b)<25) if metric=='mean' else (min(a)>t and max(b)<25)
            interesting=[k for k in unique if all(hit(j,k) for j in idx)]
            labels=[D[idx[0]][k][0][0]+'_C'+k[1] for k in sorted(interesting)]
            res.append([id,t,metric,len(common),len(unique),len(interesting),','.join(labels)])
emit('selectivity','sheets thresholdGT metric common_sites unambiguous hits labels',res)
