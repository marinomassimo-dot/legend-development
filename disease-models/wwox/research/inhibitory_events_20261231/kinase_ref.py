"""Sensitivity of the assigned short start to within-library controls. No deconvolution."""
from transfer_a1 import matrices,panels
from ordinals import save,rows,st
import sys
from pathlib import Path
import numpy as np
obs={(r['model'],r['library']):r for r in rows('kinase_tpm.tsv')}
a=[]
for acc,name,tag,samples,g,total,t in matrices(Path(sys.argv[1]),Path('unused')):
    if acc=='GSE156243':break
    if tag!='coding':continue
    short=np.array([float(obs[name,s]['S'])for s in samples])
    expected=np.array([sum(float(obs[name,s][k])for k in ('L','S','other_CDS'))for s in samples])
    assert np.allclose(t['ADK'],expected)
    for ref,keys in panels.items():
        marker=np.stack([t[q]for q in keys.split()])
        assert np.min(marker)>0
        for key,x in [('S',short),('ADK',t['ADK'])]:
            def fold(keep=-1,drop=-1):
                y=x/np.exp(np.log(marker[np.arange(len(marker))!=drop]).mean(axis=0))
                valid=np.arange(len(y))!=keep
                return st.geometric_mean(y[g&valid])/st.geometric_mean(y[~g&valid])
            lv=[fold(i)for i in range(len(x))]
            mv=[fold(drop=i)for i in range(len(marker))]
            a.append([name,key,ref,fold(),min(lv),max(lv),min(mv),max(mv)])
save('kinase_ref.tsv','model key reference fold lib_min lib_max marker_min marker_max',a)
