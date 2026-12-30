"""Public GSE110256. Descriptive only. Run python3 cortical344.py CACHE OUT."""
import csv
import gzip
import hashlib
from pathlib import Path
import sys
import numpy as np


def data(cache):
    for line in Path(__file__).with_suffix('.sha256').read_text().splitlines():
        h,f=line.split()
        assert hashlib.sha256((cache/f).read_bytes()).hexdigest()==h,f
    def rows(name):
        with gzip.open(cache/('GSE110256_'+name+'.txt.gz'),'rt') as f:
            yield from csv.reader(f,delimiter='\t')
    meta={r[0]:r[1:] for r in rows('series_matrix') if r and r[0] in
          ('!Sample_description','!Sample_geo_accession','!Sample_title')}
    code,gsm,titles=[meta['!Sample_'+k] for k in ('description','geo_accession','title')]
    names=np.array([v.split(' [')[0].strip() for v in titles])
    def matrix(kind):
        it=rows('combined.'+kind)
        head=next(it)[8:]
        assert len(set(head))==len(head)==len(set(code))==len(code)==227 and set(head)==set(code)
        genes,values=[],[]
        for r in it:
            genes.append(r[3])
            values.append(np.fromstring(' '.join(r[8:]),sep=' '))
        return genes,np.stack(values)[:,[head.index(k) for k in code]]
    genes,raw=matrix('count')
    g2,rpkm=matrix('rpkm')
    assert genes==g2 and np.isfinite(raw).all()
    return genes,raw,rpkm,names,np.array(gsm),np.array(code)


def panels():
    rows=csv.reader(Path(__file__).with_name('coverage343.tsv').open(),delimiter='\t')
    next(rows)
    g={}
    for a,h,_ in rows:
        g.setdefault(a,[]).append('Mgea5' if h=='OGA' else h.capitalize())
    g['activity']='Arc Egr1 Nptx2 Fos Npas4 Bdnf'.split()
    g['markers']='Snap25 Syt1 Syn1 Rbfox3 Map2 Gfap Aqp4 Aldh1l1 Cx3cr1 Olig2 Mbp'.split()
    return g


def normal(raw):
    positive=raw[(raw>0).all(1)]
    sf=np.median(positive/np.exp(np.log(positive).mean(1,keepdims=True)),axis=0)
    return raw/raw.sum(0)*1e6,raw/sf


def main(cache,out):
    genes,raw,rpkm,names,gsm,code=data(cache)
    idx,=np.where(names=='Acetylcysteine')[0]
    ctl=np.where(np.char.startswith(names,'Vehicle-'))[0]
    prefix,=[j for j in ctl if code[j].split('_')[0]==code[idx].split('_')[0]]
    assert len(ctl)==9 and gsm[idx]=='GSM2983370' and gsm[prefix]=='GSM2983500'
    cpm,mr=normal(raw)
    with (out/'cortical344.tsv').open('w',newline='') as f:
        write=csv.writer(f,delimiter='\t',lineterminator='\n').writerow
        write('panel gene call treated_counts median_control_counts treated_cpm min_control_cpm median_control_cpm max_control_cpm cpm_ratio mr_ratio rpkm_ratio min_omit_ratio max_omit_ratio prefix_ratio lower_vehicles equal_vehicles'.split())
        for a,panel in panels().items():
            for g in panel:
                if genes.count(g)!=1:
                    write([a,g,'not_unique' if g in genes else 'absent']+['NA']*14)
                    continue
                i=genes.index(g)
                t=cpm[i,idx]
                v=cpm[i,ctl]
                def ratio(mat):
                    den=np.median(mat[i,ctl])
                    return mat[i,idx]/den if den>0 else np.nan
                alt=np.array([np.median(np.delete(v,j)) for j in range(len(ctl))])
                omit=np.divide(t,alt,out=np.full_like(alt,np.nan),where=alt>0)
                den=cpm[i,prefix]
                vals=[raw[i,idx],np.median(raw[i,ctl]),t,v.min(),np.median(v),v.max(),ratio(cpm),ratio(mr),
                      ratio(rpkm),omit.min(),omit.max(),t/den if den else np.nan]
                write([a,g,'readable' if np.median(v)>=1 else 'low',
                       *[round(float(x),6) if np.isfinite(x) else 'NA' for x in vals],(v<t).sum(),(v==t).sum()])


if __name__=='__main__':
    main(*map(Path,sys.argv[1:]))
