"""Cross-check Npy and inhibitory markers in whole tissue and pooled hippocampal nuclei."""
import argparse
import contextlib
import csv
import gzip
import importlib.util
import io
from pathlib import Path
import numpy as np
from downstream import READER

PANEL = ('PVALB GAD1 GAD2 SLC32A1 SST NPY KCNC1 KCNC2 GABRA1 GPHN ACAN '
         'NPY1R NPY2R NPY5R FOS ARC EGR1 NPAS4 NPTX2 SARM1 SLC25A51 NMNAT2 CKB').split()


def save(name, labels, rows):
    with name.open('w', newline='') as stream:
        writer=csv.writer(stream,delimiter='\t',lineterminator='\n')
        writer.writerow(labels.split())
        for row in rows:
            writer.writerow([round(float(x),6) if isinstance(x,(float,np.floating)) else x for x in row])


def load(paths, arm, genes):
    def text(key):
        return gzip.open(next(p for p in paths if f'_{arm}_filtered_{key}' in p.name),'rt')
    with text('features') as f:
        names = [s.split('\t')[1].strip().upper() for s in f]
    assert all(names.count(g)==1 for g in genes)
    with text('matrix') as f:
        ng,n,nz = map(int,next(t for t in f if not t.startswith('%')).split())
        feat,cell,value=np.fromstring(f.read(),dtype=np.int32,sep=' ').reshape(-1,3).T
    assert ng==len(names) and nz==len(value)
    depth=np.bincount(cell-1,weights=value,minlength=n)
    mapping=np.full(ng,-1)
    mapping[[names.index(g) for g in genes]]=np.arange(len(genes))
    feature=mapping[feat-1]
    sel=feature>=0
    out=np.zeros((n,len(genes)))
    np.add.at(out,(cell[sel]-1,feature[sel]),value[sel])
    return depth,out


def main(out):
    spec=importlib.util.spec_from_file_location('public_reader',READER)
    r=importlib.util.module_from_spec(spec)
    spec.loader.exec_module(r)
    paths=r.check_inputs()
    r.GENES=PANEL
    records={}
    r.write=lambda name,h,rows: records.update({name:rows})
    with contextlib.redirect_stdout(io.StringIO()):
        r.bulk(paths)
    refit={(m,g):[v,low,high] for m,g,v,low,high in records['deletion.tsv']}
    bulk=[]
    for m,g,scope,x,y,fc,lo,hi,rel,ref in records['bulk.tsv']:
        if scope=='coding':
            bulk.append([m,g,x,y,fc,lo,hi,*refit.get((m,g),['NA']*3),ref])
    save(out/'pv_bulk.tsv','series gene control_mean_tpm loss_mean_tpm geometric omit_min omit_max centred omit_refit_min omit_refit_max neuronal',bulk)
    genes=sorted(set(PANEL+(' '.join(r.CLASSES.values())+' '+r.STATE+' C1QL2').split()))
    d0,a=load(paths,'ctrl',genes)
    d1,b=load(paths,'ko',genes)
    dep,v=np.r_[d0,d1],np.vstack([a,b])
    ko=np.arange(len(dep))>=len(d0)
    def hits(names):
        return v[:,[genes.index(g) for g in names.split()]]>0
    marks={g:hits(s) for g,s in r.CLASSES.items()}
    co=np.sum([a.sum(1)>=2 for a in marks.values()],axis=0)
    dg=hits('PROX1 C1QL2')
    rows=[]
    for mode in ('broad','exclusive','strict'):
        sel=dep>=500
        exc=sel&(co==1)&(marks['exc'].sum(1)>=2)
        inh=sel&(co==1)&(marks['inh'].sum(1)>=2)
        if mode!='broad':
            exc &= ~marks['inh'].any(1)
            inh &= ~marks['exc'][:,:3].any(1)
        if mode=='strict':
            exc &= marks['exc'].sum(1)>=3
            inh &= marks['inh'].sum(1)>=3
        groups={'exc':exc,'exc_DG':exc&dg.any(1),'exc_both':exc&dg.all(1),
                'exc_other':exc&~dg.any(1),'inh':inh,'unresolved':sel&~(exc|inh)}
        for label,s in groups.items():
            pos=np.flatnonzero(s)
            if not len(pos): continue
            bins=np.searchsorted(np.quantile(dep[s],[.2,.4,.6,.8]),dep[s],side='right')
            keys=[bins]
            if label!='unresolved':
                keys.extend(marks[label.split('_')[0]][s].T)
            if label.startswith('exc'):
                keys.extend([hits('DCX SOX11')[s].any(1),hits('CALB1')[s,0],*dg[s].T])
            _,k=np.unique(np.column_stack(keys),axis=0,return_inverse=True)
            k=k.ravel()
            sizes=np.bincount(k*2+ko[s],minlength=2*(k.max()+1)).reshape(-1,2)
            shared=sizes.min(1)
            w=shared[k]/sizes[k,ko[s].astype(int)]
            assert np.allclose(np.bincount(ko[s].astype(int),weights=w),shared.sum()) if ko[s].any() else not shared.sum()
            for g in PANEL:
                y=v[s,genes.index(g)]
                vals=[]
                for arm in [False,True]:
                    u=ko[s]==arm
                    z=w[u]
                    mean=lambda x: z@x/z.sum() if z.sum() else 'NA'
                    vals.extend([int(u.sum()),int(y[u].sum()),int((y[u]>0).sum()),int((y[u]>=2).sum()),
                                 int(y[u&(w>0)].sum()),mean(1e6*y[u]/dep[s][u]),mean(y[u]>0)])
                ratio=vals[12]/vals[5] if shared.sum() and vals[5] else 'NA'
                rows.append([mode,label,g,int(shared.sum()),*vals,ratio])
    save(out/'pv_nuclei.tsv','mode label gene weight n0 umi0 detected0 multi0 shared_umi0 cpm0 freq0 n1 umi1 detected1 multi1 shared_umi1 cpm1 freq1 ratio',rows)


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('output',type=Path)
    main(parser.parse_args().output)
