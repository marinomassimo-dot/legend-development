"""Joint reference checks, verifying constructive fits rather than independent ranges."""
from pathlib import Path
import numpy as np
from pooltransfer_hull import certify
from pentose_mix import read,save
import argparse


def main(work,out):
    inputs=read(work/'cofactor_human.tsv')
    obs={s['target']:float(s['fold']) for s in inputs if s['reference']=='CPM'}
    ref=read(out/'pentose_age.tsv')
    samples=['early1','early2','late1','late2']
    table,weights=[],[]
    for mode in ('none','exclude'):
        for method in ('two_library_means','individual_libraries'):
            def levels(g):
                vals=np.array([[float(s[k]) for k in samples] for s in ref if s['mode']==mode and
                        s['gene']==g])
                if method=='two_library_means':vals=vals.reshape(-1,2).mean(1)
                return vals.ravel()
            for genes in ['RPIA PGD','RPIA PGD TKT RPE TALDO1']:
                names=genes.split()
                matrix=np.stack([levels(g) for g in names],axis=1)
                assert np.all(matrix>0)
                class_id=np.repeat(['GAD','VGLUT'],len(matrix)//2)
                for choice in ['common_cell_shares','arbitrary_cell_shares']:
                    for tol in (1.05,1.10,1.20):
                        keep=[]
                        before=[mode,method,len(names),choice,tol]
                        result=certify(matrix,np.array([obs[g] for g in names]),tol,False,
                                       line=class_id if choice.startswith('common') else None,collect=keep)
                        table.append([*before,*result])
                        for x,y in keep:
                            if choice.startswith('common'):
                                assert np.isclose(x[class_id=='GAD'].sum(),y[class_id=='GAD'].sum())
                            for i,(mut,wt) in enumerate(zip(x,y)):
                                weights.append([*before,i,class_id[i],mut,wt])
    save(out/'pentose_joint.tsv','mode method genes constraint tolerance state iterations max_error scale KO_n WT_n separation',table)
    save(out/'pentose_witness.tsv','mode method genes constraint tolerance index gate KO WT',weights)


if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('out',type=Path)
    p.add_argument('--inputs',type=Path,default=Path(__file__).parent)
    args=p.parse_args()
    main(args.inputs,args.out)
