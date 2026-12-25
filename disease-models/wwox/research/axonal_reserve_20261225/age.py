"""Recompute the Wwox comparison via the existing resolution engine and age labels."""
import argparse
import csv
from pathlib import Path
import mosaic
import resolution
import specificity


def age_check(directory,out):
    import numpy as np
    animals=mosaic.animals(directory/'media-3.xlsx')
    age={i:d for i,_,d in animals.values()}
    assert len(age)==8 and all(age[i]==d for i,_,d in animals.values())
    results=[]
    def use(group,tag,names,totals):
        if group!='hip_glut' or tag!='subclass':
            return
        assert totals.shape[0]==len(age)
        days=np.array([age[i] for i in sorted(age)])
        for label in [0,37,42]:
            keep=days==label if label else days>0
            x=totals[keep].sum(0)
            for c,code in [(1,'nt'),(2,'safe')]:
                a,b,y=[x[0,names.index(g)]/x[c,names.index(g)] for g in ['Ckb','Nadk2','Nadk']]
                results.append([label or 'pooled',code,sum(keep),*[f'{d:.5f}' for d in [a,b,y,a/b,y/b,a/y]]])
    for _ in resolution.rows(directory,use):
        pass
    # Reconstruct the same matches by a different path and report counts.
    details=[]
    def inspect(name,weight,nlit,values):
        if name!='Wwox':
            return
        assert weight==100 and nlit==8
        k=len(specificity.TARGETS)
        for label in [0,37,42]:
            keep=[i for i in age if label==0 or age[i]==label]
            x=values[:,keep,:].sum(1)
            for c,code in [(1,'nt'),(2,'safe')]:
                def effect(start):
                    r=x[0,start:start+3]/x[c,start:start+3]
                    return r[0]/r[1]
                row=next(row for row in results if row[:2]==[label or 'pooled',code])
                assert abs(float(row[6])-effect(0))<0.00001
                details.append([int(round(x[0,-1])),int(round(x[0,k])),int(round(x[0,k+1])),
                                f'{effect(k):.5f}',f'{effect(k+3):.5f}'])
    for row in specificity.screen(directory,inspect):
        if row[:2]==['hip','Wwox']:
            break
    assert len(details)==len(results)
    with (out/'age.tsv').open('w',newline='') as stream:
        writer=csv.writer(stream,delimiter='\t',lineterminator='\n')
        writer.writerow('age_days control litters Ckb Nadk2 Nadk Ckb_over_Nadk2 Nadk_over_Nadk2 Ckb_over_Nadk weight weighted_Ckb_umi_rounded weighted_Nadk2_umi_rounded ratio_pooled_umi ratio_detection'.split())
        writer.writerows(r+d for r,d in zip(results,details,strict=True))


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('inputs',type=Path)
    parser.add_argument('out',type=Path)
    args = parser.parse_args()
    age_check(args.inputs,args.out)
