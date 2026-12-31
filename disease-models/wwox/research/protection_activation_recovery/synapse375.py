"""CC0 Wengert et al., DOI 10.12751/g-node.bqni9h. Selected electrophysiology tables."""
from pathlib import Path
import numpy as np
from zipfile import ZipFile
from xml.etree import ElementTree as E
import sys,hashlib,collections,re
from work373 import dump
def parse(f,j):
    with ZipFile(f)as z:
        names=E.fromstring(z.read('xl/workbook.xml')).findall('.//{*}sheet')
        cols=E.fromstring(z.read('xl/sharedStrings.xml'))
        strings=[''.join(t.text or '' for t in s.findall('.//{*}t'))for s in cols]
        table=E.fromstring(z.read(f'xl/worksheets/sheet{j}.xml'))
        ret={}
        for c in table.findall('.//{*}c'):
            v=c.findtext('{*}v')
            if not v:continue
            k=c.attrib['r'];tag=c.attrib.get('t')
            ret[k]=strings[int(v)] if tag=='s' else float(v) if tag in (None,'n')else v
        return ret
def verified(cache,file,sha):
    path=cache/file
    assert hashlib.sha256(path.read_bytes()).hexdigest()==sha
    return path
def ih(cache,o):
    f=verified(cache,'ih.xlsx','561bacea199e2a87dbac53839cbad601e04d0eb257a64130c68ddce529493325')
    rows=[]
    for j in (1,2):
        r=parse(f,j)
        if j==1:
            assert r['L2']=='1 = WT' and 'A421V'in r['L3']
            for i in range(2,55):
                group,mouse,m,c,v=[r[k+str(i)] for k in 'ABGIJ']
                rows.append([j,group,mouse,m,c,v])
        else:
            assert r['A1']=='WT' and 'A421V'in r['E1']
            for group,k,col in [(1,'A','C'),(2,'E','G')]:
                for key,v in r.items():
                    if not key.startswith(k)or not str(v).startswith('Cell'):continue
                    i=int(key[1:]);mouse,=re.findall(r'18\d\d',v)
                    assert [r[k+str(i+t)]for t in (1,2,4)]==['Membrane','Cytosol','Ratio membrane/cytosol']
                    m,c,v=[r[col+str(i+t)]for t in (1,2,4)]
                    rows.append([j,group,int(mouse),m,c,v])
    a=np.array(rows)
    assert a.shape==(97,6)
    assert np.allclose(a[:,3]/a[:,4],a[:,5],rtol=1e-6)
    report=[]
    for j in (1,2,0):
        s=a[a[:,0]==j] if j else a
        for g in (1,2):
            t=s[s[:,1]==g]
            mice=np.unique(t[:,2])
            x=t[:,3:]
            # Absolute channel intensities differ in scale by worksheet. Never pool them.
            per=np.array([t[t[:,2]==i,3:].mean(0) for i in mice])
            geo=np.exp(np.array([np.log(t[t[:,2]==i,3:]).mean(0) for i in mice]).mean(0))
            assert np.isclose(geo[0]/geo[1],geo[2])
            for k,what in enumerate(('membrane','cytosol','ratio')):
                if j==0 and k!=2:continue
                q=per[:,k]
                loo=[np.delete(q,i).mean()for i in range(len(q))]
                report.append([j,'WT'if g==1 else 'A421V',what,len(t),len(mice),np.mean(x[:,k]),np.mean(q),geo[k],np.min(loo),np.max(loo)])
    dump(o/'membrane375.tsv','sheet group measure cells mice cell_average mouse_average mouse_geometric omit_mouse_min omit_mouse_max',report)
def summarise(cache,o):
    f=verified(cache,'raw.xlsx','9e0ed68fe28062b4a443445cd17805f8ef481ab0dc8a6bc555a0626b5c90fe7d')
    info=[];res=[];tab=[];types=[]
    for j in range(11,15):
        r=parse(f,j)
        age='P16-21' if j<13 else 'P32-42'
        group='WT'if j%2 else 'A421V'
        base=[j,age,group]
        date=2 if j==11 else 3
        cols=[k[:-1]for k in r if re.fullmatch('(?:[D-Z]|[A-Z]{2})'+str(date),k)]
        assert len(cols)==[64,43,36,36][j-11]
        assert all(r.get(c+str(date+1))for c in cols)
        cs=[' '.join(str(r.get(k+str(date+9),'-')).strip().split())for k in cols]
        types.append([*base,len(cols),sum(k.startswith('PV-IN = presynaptic')for k in cs),sum(k=='not connected'for k in cs),sum(k.lower().startswith('connected,')for k in cs),sum(k=='-'for k in cs)])
        for hz in (20,40,80,120):
            start,=[int(k[1:]) for k,v in r.items()if k.startswith('B')and k[1:].isdigit()and v==str(hz)+' Hz'and 15<int(k[1:])<80]
            size=hz//4
            assert np.array_equal([r.get('C'+str(start+i)) for i in range(size)],np.arange(1,size+1))
            amp=lambda val:-val if isinstance(val,float)else np.nan
            q=np.array([[amp(r.get(c+str(t))) for t in range(start,start+size)]for c in cols])
            take=np.isfinite(q).any(1)
            q=q[take];days=np.array([r[k+str(date)]for k in cols])[take]
            valid=np.isfinite(q);complete=valid.all(1)
            assert np.all(valid[:,0])
            first=q[:,0];idx=np.max(np.arange(size)*valid,axis=1);last=q[np.arange(len(q)),idx]
            assert np.all(first>0)
            stop=idx==size-1
            info.append([*base,hz,start,len(cols),len(q),len(set(days)),sum(stop),sum(complete),sum(~valid[:,0:5].all(1)),sum(~valid[:,-5:].all(1)),sum(~valid.flatten()),sum(q.flatten()<=0),np.mean(first),np.mean(last),np.nanmean(q[:,-1]),np.mean(last/first),np.nanmean(q[:,-1]/first)])
            def avg(x):return np.mean(x)if len(x)else np.nan
            for label,flag in [('all',np.ones(len(q),bool)),('complete',complete),('first_end',stop)]:
                x=q[flag];dt=days[flag];a=x[:,0];b=x[:,-1]
                finite=np.isfinite(b)
                def dmean(z):return avg([np.mean(z[dt==i])for i in set(dt)])if np.isfinite(z).all()else np.nan
                loo=[np.mean(b[dt!=i])for i in set(dt)] if len(set(dt))>1 and all(finite)else [np.nan]
                res.append([*base,hz,label,len(x),sum(finite),len(set(dt)),avg(a),avg(b),avg(b/a),avg(b)/avg(a),dmean(a),dmean(b),min(loo),max(loo),avg(x[:,:5]),avg(x[:,-5:])])
            for p in range(size):
                vs=q[:,p];use=np.isfinite(vs)
                tab.append([*base,hz,p+1,sum(use),avg(vs[use]),avg(vs[complete]),avg(vs[use]/first[use])])
    dump(o/'types375.tsv','sheet age group tested explicitly_PV not_connected connected_uncertain unmarked',types)
    dump(o/'trains375.tsv','sheet age group Hz row tested cols dates at_last complete missing_first5 missing_last5 gaps nonpositive mean_1 mean_last_available mean_end ratio_last_available mean_end_ratio',info)
    dump(o/'output375.tsv','sheet age group Hz selection n n_last dates first last mean_ratio ratio_means day_first day_last omit_day_min_last omit_day_max_last first5 last5',res)
    dump(o/'pulses375.tsv','sheet age group Hz index n observed complete_mean normalized',tab)
if __name__=='__main__':
    cache,out=map(Path,sys.argv[1:])
    ih(cache,out);summarise(cache,out)
