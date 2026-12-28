from pathlib import Path
import xml.etree.ElementTree as ET
from zipfile import ZipFile


def cells(path,n=1):
    with ZipFile(path) as z:
        strings=[''.join(j.itertext()) for j in ET.fromstring(z.read('xl/sharedStrings.xml'))]
        root=ET.fromstring(z.read('xl/worksheets/sheet%d.xml'%n))
        r={}
        for c in root.findall('.//{*}c'):
            val=c.findtext('{*}v')
            if val is not None and val!='':
                r[c.attrib['r']]=strings[int(val)] if c.attrib.get('t')=='s' else float(val)
        return r

import hashlib
import urllib.request
import sys
import numpy as np
from statecell import save


def get(cache,fig):
    name=f'elife-26177-fig{fig}-data1-v2.xlsx'
    path=cache/name
    if not path.exists():
        url='https://cdn.elifesciences.org/articles/26177/'+name
        with urllib.request.urlopen(url,timeout=40) as f:
            data=f.read()
        path.write_bytes(data)
    assert hashlib.sha256(path.read_bytes()).hexdigest()=={
        4:'d73af7f3afc98ec197450321686722e1fc24d31c5145217a8e5d377ca7fabec3',
        5:'1b0357b8d5f3159b547526ccb4ddbb119b2dabfdd5bdad9250fb6fce6d1e7e8a'}[fig]
    return cells(path)


def run(cache,out):
    cache.mkdir(exist_ok=True,parents=True)
    out.mkdir(exist_ok=True,parents=True)
    rows=[]
    diffs=[]
    for fig in (4,5):
        d=get(cache,fig)
        blocks={}
        for pos,label in d.items():
            if not isinstance(label,str) or 'inhibition' not in label or 'Panel' not in label:continue
            i=int(pos[1:])+1
            ch=''.join(chr(ord(pos[0])+k) for k in (1,2,3))
            assert [d[c+str(i)] for c in ch]==['Pre','Light','Post']
            cell='PV' if 'PV' in label else 'SST'
            condition='non_anesthetized' if 'non-anesthetized' in label else 'anesthetized'
            start='Down' if 'Down' in label else 'Up'
            values=[]
            while ch[0]+str(i+1) in d and isinstance(d[ch[0]+str(i+1)],float):
                i+=1
                values.append([d[c+str(i)] for c in ch])
            a=np.array(values)
            assert len(a)>=7 and a.shape[1]==3
            block=(condition,start,cell)
            assert block not in blocks
            blocks[block]=a
            x=a[:,1:]-a[:,:1]
            for j,phase in enumerate(['Light','Post']):
                z=x[:,j]
                om=(z.sum()-z)/(len(z)-1)
                rows.append([fig,pos,*block,phase,len(z),*a.mean(0),z.mean(),np.median(z),
                             (z>0).sum(),(z==0).sum(),om.min(),om.max()])
        assert len(blocks)==8
        for cond,start in sorted(set(k[:2] for k in blocks)):
            for j,phase in enumerate(['Light','Post'],1):
                pv,ss=[np.diff(blocks[cond,start,k][:,[0,j]],axis=1).ravel() for k in ('PV','SST')]
                leave=lambda x:(x.sum()-x)/(len(x)-1)
                opposite=np.r_[leave(pv)-ss.mean(),pv.mean()-leave(ss)]
                diffs.append([fig,cond,start,phase,pv.mean()-ss.mean(),opposite.min(),opposite.max()])
    save(out/'two_clock.tsv','figure position condition start silenced interval n pre light post change median_change positive zero delete_min delete_max',rows)
    save(out/'two_clock_difference.tsv','figure condition start interval PV_minus_SST delete_min delete_max',diffs)


if __name__=='__main__':
    run(*map(Path,sys.argv[1:]))

