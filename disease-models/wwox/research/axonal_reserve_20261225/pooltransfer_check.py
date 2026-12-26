"""Sensitivity checks on mixtures across developmental windows, and exclusions in H9."""
from pooltransfer import *
import nrfwindow_check


def maturity(age,out):
    old=nrfwindow_check.PANEL
    with tempfile.TemporaryDirectory() as tmp:
        tmp=Path(tmp)
        try:
            nrfwindow_check.PANEL=TARGETS
            nrfwindow_check.main(age,tmp)
        finally:
            nrfwindow_check.PANEL=old
        (out/'pooltransfer_detail.tsv').write_bytes((tmp/'nrfwindow_check.tsv').read_bytes())
        d=rows(tmp/'nrfwindow_check.tsv')
    tab=[]
    for arm in ['none','exclude','strict']:
        for tag in ['GAD','VGLUT']:
            sample={r['gene']:r for r in d if r['gate']==tag and r['mode']==arm}
            x,y=[np.array([float(sample[g][c]) for c in ('early1','early2','late1','late2')]) for g in ['NNT','NADK2']]
            z=sum(x[:2])*sum(y[2:])/(sum(y[:2])*sum(x[2:])) if sum(y[:2])*sum(x[2:]) else 'NA'
            shift=[sample[g]['early_over_late'] for g in ['NNT','NADK2','PGD','SLC2A1']]
            tab.append([arm,tag,sample['NNT']['n_each'],*shift,z,min(float(sample['NADK2']['detect'+str(i)]) for i in range(1,5))])
    save(out/'pooltransfer_check.tsv','mode gate weight NNT NADK2 PGD GLUT1 NNT_over_NADK2 min_nadk2_detection_weight',tab)


def broad(out):
    data=rows(out/'pooltransfer_reference.tsv')
    obs={r['target']:float(r['fold']) for r in rows(out/'pooltransfer_organoid.tsv')}
    def response(x):
        return np.array([x['NNT']/x['NADK2'],np.prod([x[k] for k in SYN],axis=0)**.25,x['NNT'],x['NADK2'],x['PGD'],x['SLC2A1']])
    target=response(obs)
    # Pooled grid across three windows. Allow composition to move either way.
    windows=['early','mid','later']
    def build(t):
        values={r['gene']:[float(r['median_A']),float(r['median_B'])] for r in data if r['comparison']==f'line1_{t}_Hepa_vs_Thy1'}
        f=np.linspace(0,1,101)
        return response({g:u*f+v*(1-f) for g in TARGETS+SYN if (q:=RENAME.get(g,g)) in values for u,v in [values[q]]})
    grids={t:build(t) for t in windows}
    tab=[]
    for loss in windows:
        for ctrl in windows:
            test=grids[loss][:,:,None]/grids[ctrl][:,None,:]
            error=np.maximum(test/target[:,None,None],target[:,None,None]/test)
            for n in [2,4,5,6]:
                best=error[:n].max(0)
                i,j=np.unravel_index(best.argmin(),best.shape)
                tab.append([loss,ctrl,n,int((best<=1.1).sum()),int((best<=1.2).sum()),int((best<=1.3).sum()),
                            best[i,j],i,j,*test[:,i,j]])
    save(out/'pooltransfer_broad.tsv','loss_stage control_stage features fits10 fits20 fits30 worst_factor grid_loss grid_ctrl NNT_over_NADK2 syn NNT NADK2 PGD GLUT1',tab)


if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('age',type=Path)
    p.add_argument('out',type=Path)
    a=p.parse_args()
    broad(a.out)
    maturity(a.age,a.out)
