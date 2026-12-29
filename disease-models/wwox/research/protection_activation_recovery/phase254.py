"""Striatal K, monoamines and glutamate. PMID 37774097, Fig. 1 source files.
python3 phase254.py SOURCE_DIR OUT
Fetch 42240483,42240501,42240510 from https://doi.org/10.6084/m9.figshare.24072729.v1
under source-ID.pzfx (first two) and source-ID.prism (last). Hash verified before parsing.
"""
import csv, io, json, zipfile, hashlib, sys, itertools
import numpy as np
from pathlib import Path
from xml.etree import ElementTree as ET
from ph242 import save
PIN={'42240483':'fb6938ab81ebb3d4bbe23b0ae9f544a7b9c3148e17e29e45c3f07a12d659e5e2',
     '42240501':'524dbf178ecc8b28fe644b8ad853746ce99f6a805b9af75350c985c185a4ce1a',
     '42240510':'a5f9179e29347d1bb64b4dce9c8ca0a75321ac2b5b4ffef3b9ee54b44932432a'}
DOSES=(2.5,3.5,5.)
def fetch(base,i):
    p=base/('source-'+i+('.prism' if i=='42240510' else '.pzfx'))
    assert hashlib.sha256(p.read_bytes()).hexdigest()==PIN[i]
    return p
def series(base,phase):
    x=ET.parse(fetch(base,'42240483' if phase=='dark' else '42240501'))
    for t in x.iter():
        t.tag=t.tag.split('}')[-1]
    assert len(list(x.iter('Table')))==4
    for t,name in zip(x.iter('Table'),['K','NE','DA','5-HT']):
        assert t.findtext('Title').startswith(name)
        axis=t.find('XColumn') if t.find('XColumn') is not None else t.find('RowTitlesColumn')
        ticks=[int(i.text)for i in axis.iter('d')]
        assert ticks==np.multiply(60 if phase=='dark'else 20,range(-1,5)).tolist()
        for code,c in enumerate(t.findall('YColumn')):
            assert float(''.join(c.find('Title').itertext()).split()[0])==DOSES[code]
            data=[];ok=[]
            for sc in c.findall('Subcolumn'):
                if not any(d.text for d in sc):continue
                assert len(sc)==6 and all(d.text for d in sc)
                assert [sc[-1].attrib]==[sc[-2].attrib]
                data.append([float(d.text.replace(',','.'))for d in sc])
                ok.append([d.get('Excluded','0')=='0'for d in sc])
            yield name,code,np.array(data),np.array(ok)
def glu(base,phase):
    with zipfile.ZipFile(fetch(base,'42240510'))as z:
        def js(n):return json.loads(z.read(n))
        for t in js('document.json')['sheets']['data']:
            p=js('data/sheets/'+t+'/sheet.json')
            if phase not in p['title']:continue
            assert 'last two hours' in p['title']
            name='Glu' if '(glu)' in p['title'] else 'K_glu'
            w=p['table'];assert w['format']=='column'
            rows=list(csv.reader(io.StringIO(z.read('data/tables/'+w['uid']+'/data.csv').decode())))
            assert all(len(r)==4 and not r[0]for r in rows)
            for k,uid in enumerate(w['dataSets']):
                d=js('data/sets/'+uid+'.json')
                assert len(d['replicates'])==1 and not d['replicates'][0].get('cellAttributes')
                assert float(d['title']['string'])==DOSES[k]
                yield name,k,np.array([float(r[k+1])for r in rows if r[k+1]])
def contrast(x,y):
    # mean y minus mean x, leave one out and fixed group-size exchangeability sensitivity
    a=len(x); b=len(y); d=y.mean()-x.mean()
    omit=([(y.sum()-v)/(b-1)-x.mean() for v in y] if b>1 else [])
    omit+=([y.mean()-(x.sum()-u)/(a-1) for u in x] if a>1 else [])
    merged=np.r_[x,y]
    ix=np.asarray(list(itertools.combinations(range(a+b),a)))
    vals=merged[ix].sum(axis=1)
    per=(merged.sum()-vals)/b-vals/a
    return [a,b,d,min(omit),max(omit),len(ix),np.mean(abs(per)>=abs(d)-1e-8)]
def holm(rows):
    idx=sorted(range(len(rows)),key=lambda i:rows[i][-1])
    v=0
    for rank,i in enumerate(idx):
        v=max(v,min(1,rows[i][-1]*(len(rows)-rank)))
        rows[i].append(v)
def run(base,out):
    info=[];time=[];pairs=[];means=[];flags=[]
    for phase in ('light','dark'):
        measures={}
        def add(name,s,k,v):
            measures.setdefault((name,s),{})[k]=np.asarray(v)
        for name,k,x,ok in series(base,phase):
            q=ok[:,-1]; raw=x[q];post=raw[:,4:].mean(axis=1)
            assert all(q==ok[:,4])
            add(name,'late',k,post)
            add(name,'all_rows',k,x[:,4:].mean(axis=1))
            add(name,'change_from_column_2',k,post-raw[:,1])
            add(name,'last_minus_penultimate',k,raw[:,5]-raw[:,4])
            flags.append([phase,name,DOSES[k],len(q),q.sum(),raw[:,1].mean(),np.mean(raw[:,0]),np.sum(~ok[:,1]&q)])
            for j in range(6):
                a=raw[:,j]
                time.append([phase,name,DOSES[k],j+1,len(a),ok[q,j].sum(),a.mean(),a.std(ddof=1)/np.sqrt(len(a))])
        for name,k,x in glu(base,phase):add(name,'late',k,x)
        for (name,s),groups in measures.items():
            assert sorted(groups)==[0,1,2]
            for k,x in groups.items():
                means.append([phase,name,s,DOSES[k],len(x),x.mean(),np.median(x),x.std(ddof=1)/np.sqrt(len(x)) if len(x)>1 else 'NA'])
            for a,b in [(0,1),(1,2),(0,2)]:
                pairs.append([phase,name,s,DOSES[a],DOSES[b],*contrast(groups[a],groups[b])])
    for s in {r[2]for r in pairs}:
        part=[r for r in pairs if r[2]==s]
        assert len(part)==(36 if s=='late' else 24)
        holm(part)
    save(out/'flags254.tsv','phase readout perfusate_mM series late_usable column2_mean column1_mean column2_exclusions_within_late',flags)
    save(out/'ordinal254.tsv','phase readout perfusate_mM position late_usable unflagged_here mean_including_flagged_in_late_set sem',time)
    save(out/'means254.tsv','phase readout view perfusate_mM n mean median sem',means)
    save(out/'steps254.tsv','phase readout view low_mM high_mM n_low n_high mean_difference omit_min omit_max assignments p_exchangeability_two_sided holm_in_view',pairs)
if __name__=='__main__':run(*map(Path,sys.argv[1:]))
