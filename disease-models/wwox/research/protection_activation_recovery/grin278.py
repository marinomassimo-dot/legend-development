"""Cross-check receptor-related RNA on three denominators using prior pinned inputs.
From root, python3 grin278.py OUT
"""
from tissue176 import readtissue
from repeated216 import counts, REGIONS, tagsets, design, test
from interaction249 import dump
import sys,numpy as np
from pathlib import Path
def run(out):
    gs='GRIN1 GRIN2D GRIN2C GRIN2B GRIN2A SLC6A8 CKMT1'.split()
    refs=['SYN1 SNAP25 SYT1 MAP2','GAD1 GAD2 SLC32A1','DCX SOX11','GRIN1']
    rows=[]
    for study,kind,data,ctrl,mat in readtissue(set(gs+' '.join(refs).split())):
        for g in gs:
            for ref in refs:
                if g==ref:continue
                y=data[g]
                x=np.stack([data[t]for t in ref.split()])
                res=[study,kind,g,ref.replace(' ','-'),sum(ctrl),sum(~ctrl),min(y[ctrl]),min(y[~ctrl]),sum(y>0)]
                if min(y)<=0 or x.min()<=0:rows.append(res+[np.nan]*5);continue
                norm=np.log2(x).mean(0)
                v=np.log2(y)
                def compare(w):
                    return 2**(w[~ctrl].mean()-w[ctrl].mean())
                omit=[2**(np.delete((v-norm)[~ctrl],i).mean()-(v-norm)[ctrl].mean())for i in range(sum(~ctrl))]
                omit+=[2**((v-norm)[~ctrl].mean()-np.delete((v-norm)[ctrl],i).mean())for i in range(sum(ctrl))]
                rows.append(res+[compare(v),compare(norm),compare(v-norm),min(omit),max(omit)])
    dump(out/'grin278.tsv','study kind gene reference ctrl ko min_ctrl min_ko npositive raw ref relative loo_low loo_high',rows)
    rows=[]
    names,data=counts();tags,complete=tagsets(names)
    for group,participants,reg in [('forebrain',tags,REGIONS[:3]),('complete',complete,REGIONS)]:
        k=design(names,participants,reg)
        for g in gs:
            for ref in refs:
                if g==ref:continue
                x=np.stack([data[t][k]for t in (g+' '+ref).split()])
                for i,region in enumerate([*reg,'tag_average']):
                    v=x if i==len(reg)else x[:,i:i+1]
                    stats=[np.nan]*8
                    if v.min()>0:
                        a=np.log2(v).mean(1)
                        stats=test(a[0]-a[1:].mean(0),participants)
                    rows.append([group,len(participants),region,g,ref.replace(' ','-'),v.min(),*stats])
    dump(out/'p47t278.tsv','group n region gene reference min_count ratio min_loo max_loo male female equal_sex extreme restricted_labels',rows)
if __name__=='__main__':run(Path(sys.argv[1]))
