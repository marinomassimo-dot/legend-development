"""Subset of the UCSC public organoid browser. Scope limited to non-WWOX reference."""
from pathlib import Path
import json
import gzip
import zlib
import csv
import hashlib
import urllib.request
import numpy as np
from pv_transfer import save

D=Path(__file__).parent
URL='https://cells.ucsc.edu/brain-dev-organoids/organoid-2month-human/'
NAMES='celltype_reannot line organoid nUMI'.split()
GENES=('NPY GAD1 GAD2 SLC32A1 SST PVALB DLX1 DLX2 LHX6 FOXG1 POU3F4 MKI67 NPY1R NPY2R NPY5R '
       'WWOX NMNAT2 SARM1 SLC25A51 MCART1 NAMPT NADK2 NADKD1 SIRT3 MPC1 BRP44L CKB SLC6A8 SLC16A7 '
       'SYN1 SYT1 SNAP25 MAP2 NPTX2 GPHN SLC7A11 NMRK1 GSS SLC1A1 SLC17A7').split()


def inputs(path):
    path.mkdir(exist_ok=True,parents=True)
    records=[]
    def get(name,remote=None,region=None):
        target=path/name
        if not target.exists():
            req=urllib.request.Request(URL+(remote or name))
            if region:
                offset,size=region
                req.add_header('Range',f'bytes={offset}-{offset+size-1}')
            with urllib.request.urlopen(req,timeout=75) as resp:
                if region and resp.status!=206: raise RuntimeError('Check byte ranges')
                data=resp.read()
                if region and len(data)!=size:raise ValueError(name)
            target.write_bytes(data)
        records.append(hashlib.sha256(target.read_bytes()).hexdigest()+' '+name)
        return target.read_bytes()
    meta=json.loads(get('dataset.json'))
    features=json.loads(get('exprMatrix.json'))
    for f in NAMES:
        get(f+'.gz','metaFields/'+f+'.bin.gz')
    for g in GENES:
        if g in features:get(g+'.bin','exprMatrix.bin',features[g])
    return records


def load(path):
    meta=json.loads((path/'dataset.json').read_text())
    features=json.loads((path/'exprMatrix.json').read_text())
    n=meta['sampleCount']
    dct={}
    for m in meta['metaFields']:
        f=m['name']
        if f in NAMES:
            vals=np.frombuffer(gzip.decompress((path/(f+'.gz')).read_bytes()),m['arrType'].lower())
            assert len(vals)==n
            if 'valCounts' in m:
                assert np.array_equal(np.bincount(vals),[num for label,num in m['valCounts']])
                vals=np.array([label for label,num in m['valCounts']])[vals]
            dct[f]=vals
    expres={}
    for g in GENES:
        if g not in features: continue
        b=zlib.decompress((path/(g+'.bin')).read_bytes())
        pos=2+int.from_bytes(b[:2],'little')
        assert b[2:pos].decode()==g
        val=np.frombuffer(b,'<f4',offset=pos)
        assert len(val)==n and np.all(val>=0)
        expres[g]=val.astype(float)
    return dct,expres


def analyze(path,out):
    dct,c=load(path)
    c.update({'GAD_any':np.maximum(c['GAD1'],c['GAD2']),'NPY_dividing':np.minimum(c['NPY'],c['MKI67'])})
    lab=dct['celltype_reannot']
    group,unit=np.unique(dct['organoid'],return_inverse=True)
    unit=unit.ravel()
    depth=dct['nUMI']
    rows=[]
    for category in np.unique(lab):
        sel=lab==category
        for g,y in c.items():
            rows.append([category,int(sel.sum()),len(np.unique(unit[sel])),g,int((y[sel]>0).sum()),np.mean(y[sel]>0)])
    save(out/'cortical.tsv','class n organoids measure detected fraction',rows)
    rows=[]
    for source,dest in [('GE NPCs','MGE/CGE inhibitory neurons'),('GE NPCs','LGE inhibitory neurons'),
                        ('Cortical NPCs','Cortical excitatory neurons')]:
        for small in ['all','GAD_positive','MKI67_undetected']:
            select=np.isin(lab,[source,dest])
            if small=='GAD_positive':select &= c['GAD_any']>0
            if small=='MKI67_undetected':select &= c['MKI67']==0
            a=np.flatnonzero(select)
            arm=(lab[a]==dest).astype(int)
            for bins in [1,5,10]:
                k=np.searchsorted(np.quantile(depth[a],np.arange(1,bins)/bins),depth[a],side='right')
                k+=unit[a]*bins
                freq=np.bincount(k*2+arm,minlength=len(group)*bins*2).reshape(-1,2)
                weight=freq.min(1)
                w=weight[k]/freq[k,arm]
                assert np.allclose(np.bincount(arm,weights=w),weight.sum())
                per=weight.reshape(len(group),bins).sum(1)
                eligible=per>=10
                for gene,y in c.items():
                    z=np.zeros((len(group),2))
                    np.add.at(z,(unit[a],arm),w*(y[a]>0))
                    means=z.sum(0)/weight.sum()
                    drop=(z.sum(0)-z)/(weight.sum()-per[:,None])
                    diff=drop[:,0]-drop[:,1]
                    positive=(z[:,0]>z[:,1]+1e-12)&eligible
                    negative=(z[:,0]<z[:,1]-1e-12)&eligible
                    rows.append([source,dest,small,bins,weight.sum(),gene,*means,means[0]-means[1],
                                 diff.min(),diff.max(),int(positive.sum()),int(negative.sum()),int(eligible.sum())])
    save(out/'cortical_match.tsv','source destination subset bins weight gene frequency_source frequency_destination difference omit_min omit_max positive negative eligible_organoids',rows)


if __name__=='__main__':
    import argparse
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('inputs',type=Path)
    parser.add_argument('output',type=Path,nargs='?')
    args=parser.parse_args()
    checks=inputs(args.inputs)
    if not args.output:
        print('\n'.join(checks))
    elif checks!=(D/'cortical.sha256').read_text().splitlines():
        raise ValueError('Verify source snapshot')
    else:
        analyze(args.inputs,args.output)
