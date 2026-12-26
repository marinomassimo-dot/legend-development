"""Cross-check a post hoc NNT/NADK2 contrast in public human cell references and carrier perturbations."""
from pathlib import Path
import numpy as np
import csv, tempfile, argparse
import nrfwindow, h9, stage, redox_fork, perturb
from pv_transfer import save

EXTRA={'NNT':'ENSG00000112992','SLC2A1':'ENSG00000117394','ALDH18A1':'ENSG00000059573',
       'PYCR1':'ENSG00000183010','PYCR2':'ENSG00000143811','LIAS':'ENSG00000121897'}
TARGETS=['NNT','NADK2','NADK','SLC25A51','ALDH18A1','PYCR1','PYCR2','LIAS','DLAT','MECR','SLC2A1','PGD','WWOX','CKB']
RENAME={'NADK2':'NADKD1','SLC25A51':'MCART1'}
SYN=['SYN1','SNAP25','SYT1','MAP2']


def rows(path):
    with path.open()as f:
        return list(csv.DictReader(f,delimiter='\t'))


def spheroids(cache,out):
    old=nrfwindow.PANEL,redox_fork.PANEL
    with tempfile.TemporaryDirectory() as tmp:
        tmp=Path(tmp)
        try:
            nrfwindow.PANEL=[RENAME.get(k,k) for k in TARGETS+SYN]
            nrfwindow.spheroids(cache,tmp)
            redox_fork.PANEL=TARGETS+SYN
            redox_fork.line(tmp)
        finally:
            nrfwindow.PANEL,redox_fork.PANEL=old
        (out/'pooltransfer_reference.tsv').write_bytes((tmp/'nrfwindow_glia.tsv').read_bytes())
        ref=rows(tmp/'nrfwindow_glia.tsv')
        d=[r for r in rows(tmp/'redox_fork_line.tsv') if r['denominator']=='CPM']
        measured={r['gene']:float(r['fold']) for r in d}
        save(out/'pooltransfer_organoid.tsv','target fold omit_min omit_max',
             [[r['gene'],r['fold'],r['omit_min'],r['omit_max']] for r in d])
    def pos(a):
        return np.array([a['NNT']/a['NADK2'],a['NNT'],a['NADK2'],
                         np.prod([a[g] for g in SYN],axis=0)**.25,a['SLC2A1']])
    target=pos(measured)
    table=[['WWOX','observed',*target]]
    for name in sorted(set(r['comparison'] for r in ref)):
        if not name.startswith('line1_') or not name.endswith('Thy1'):continue
        v={r['gene']:[float(r['median_A']),float(r['median_B'])] for r in ref if r['comparison']==name}
        f=np.linspace(0,1,101)
        # Interpolate transcript abundance, then form ratios, without interpreting a weight as a cell fraction.
        grid=pos({g:u*f+t*(1-f) for g in TARGETS+SYN if (q:=RENAME.get(g,g)) in v for u,t in [v[q]]})
        assert (grid>0).all()
        table.append([name,'pure_glia_over_neuron',*(grid[:,-1]/grid[:,0])])
        for tolerance in [None,1.1,1.2,1.3]:
            i,j=np.triu_indices(101)
            fold=grid[:,j]/grid[:,i]
            keep=np.ones(len(i),bool) if not tolerance else abs(np.log(fold[3]/target[3]))<=np.log(tolerance)
            if np.any(keep):
                for label,fun in [('min',np.min),('max',np.max)]:
                    table.append([name,label+'_syn_'+str(tolerance),*fun(fold[:,keep],axis=1)])
    save(out/'pooltransfer_mix.tsv','group condition NNT_over_NADK2 NNT NADK2 syn GLUT1',table)


def age_series(age,out):
    old=stage.GENES,h9.GENES
    with tempfile.TemporaryDirectory() as tmp:
        try:
            stage.GENES=h9.GENES=sorted(set(stage.GENES+TARGETS))
            stage.contrast(age,Path(tmp),h9.read,'age.tsv')
        finally:
            stage.GENES,h9.GENES=old
        data=rows(Path(tmp)/'age.tsv')
    table=[]
    for group in ('GAD','VGLUT'):
        for method in ('raw','depth','identity','extended'):
            v={}
            for g in TARGETS:
                sub=[r for r in data if r['gate']==group and r['method']==method and r['gene']==g]
                if not sub:continue
                assert [int(r['library']) for r in sub]==[1,2,3,4]
                x=np.array([float(r['per_10000']) for r in sub])
                h=np.array([float(r['detected_weight']) for r in sub])
                table.append([group,method,g,*x,*h,sum(x[:2])/sum(x[2:]) if sum(x[2:]) else 'NA'])
                v[g]=x
            a,b=v['NNT'],v['NADK2']
            table.append([group,method,'NNT/NADK2',*[z/y if y else 'NA' for z,y in zip(a,b)],*['NA']*4,
                          (sum(a[:2])*sum(b[2:]))/(sum(b[:2])*sum(a[2:])) if sum(b[:2])*sum(a[2:]) else 'NA'])
    save(out/'pooltransfer_age.tsv','gate method target early1 early2 late1 late2 seen1 seen2 seen3 seen4 early_over_late',table)


def carrier(cache,out):
    meta,plain,stress=perturb.FILES
    with perturb.read(cache,meta) as f:
        keys=perturb.crosswalk(f)
    table=[]
    for state,path in [('baseline',plain),('MPP',stress)]:
        with perturb.read(cache,path) as f:
            rd=csv.reader(f)
            h=next(rd)[1:]
            assert set(h)<=set(keys) and len(h)==12
            idx={v:k for k,v in {**perturb.GENES,**EXTRA}.items()}
            x={idx[g]:np.array(v,float) for g,*v in rd if g in idx}
        x['NNT/NADK2']=x['NNT']/x['NADK2']
        x['NNT/NADK']=x['NNT']/x['NADK']
        for treated,ref in [('shMCART1','shScramble'),('oeMCART1','oeNC'),('oeNC','shScramble')]:
            def group(s):
                return [h.index(s+('_MPP' if state=='MPP' else '')+f'_{i}') for i in (1,2,3)]
            i,j=group(treated),group(ref)
            for k in TARGETS+['NNT/NADK2','NNT/NADK']:
                if k not in x:continue
                z=x[k]
                fc=perturb.compare(z,i,j)
                table.append([state,treated,ref,k,np.mean(z[i]),np.mean(z[j]),*fc])
    save(out/'pooltransfer_carrier.tsv','condition arm comparator target mean_arm mean_ref fold omit_low omit_high',table)


if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    for name in ('cache','age','external','out'):p.add_argument(name,type=Path)
    a=p.parse_args()
    spheroids(a.cache,a.out)
    carrier(a.external,a.out)
    age_series(a.age,a.out)
