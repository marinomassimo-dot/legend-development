"""Nonnegative mixture envelopes and redox consistency. Run python3 mixture256.py OUT from root.
All necessary claims are conditional on source profile, the anchor panel and cell selection.
"""
import numpy as np
from pathlib import Path
import sys
from pooled256 import Counts,dump
from collections import defaultdict
ANCHORS={'A1':'GLUL ALDOC ATP1A2 SLC1A2','A2':'SLC6A11 ALDH7A1 FGFR3 GJA1',
         'N1':'SYN1 SNAP25 SYT1 MAP2','N2':'STMN2 ELAVL3 RBFOX1 CELF4'}
MODULES={'GSH':'GCLC GCLM GSS','recycling':'GSR','PPP':'G6PDX PGD',
         'other_NADPH':'IDH1 ME1','peroxide':'GPX1 PRDX1 PRDX2 CAT',
         'lipid':'GPX4 AIFM2','stress':'HMOX1 NQO1 SLC7A11',
         'thiol':'TXN1 TXNRD1','mito':'PRDX3 TXN2 TXNRD2 SOD2'}
# Candidate redox genes and compositional controls are not used in astrocyte or neuronal selection.
TARGETS='SLC4A4 SLC9A1 WWOX GCLC GSR'.split()
def ratio(x,y):return float(x/y) if y>0 else np.nan
def main(out):
    d=Counts()
    symbols=list(dict.fromkeys(' '.join([*ANCHORS.values(),*MODULES.values(),*TARGETS]).split()))
    idx=d.loc(' '.join(symbols))
    masks=d.select()
    for c in ('Astro','Exc','Inh','Oligo'):
        masks[c+'_broad']=d.broad[c]>=2
    rows=[];sens=[];ward=[];panel=[]
    for bins in (1,5,10):
        stats={}
        for name,mask in masks.items():
            w,v=d.weight(mask,bins)
            if not w:continue
            groups=d.layer(v,idx)
            for a,(cm,raw,det,n)in enumerate(groups):
                stats[name,a]=dict(zip(symbols,cm))
            for panelname,g in MODULES.items():
                anchor=g.split();f=[symbols.index(t)for t in anchor]
                cc,kk=groups
                co,ko=[sum(x[0][f])for x in groups]
                supported=[j for j in f if min(cc[1][j],kk[1][j])>=10]
                higher=sum(kk[0][j]>cc[0][j] for j in supported)
                panel.append([name,bins,w,panelname,len(anchor),sum(cc[1][f]),sum(kk[1][f]),co,ko,ratio(ko,co),len(supported),higher])
                for j in f:
                    ward.append([name,bins,w,panelname,symbols[j],cc[1][j],kk[1][j],cc[0][j],kk[0][j],cc[2][j],kk[2][j],ratio(kk[0][j],cc[0][j])])
        for kind in ('A','N'):
            refs=('Astro',) if kind=='A' else ('Exc','Inh')
            recv=('Exc','Exc_broad','E_DG','E_other','Inh','Inh_broad') if kind=='A' else ('Astro','Astro_broad','A_alt','Oligo','Oligo_broad','OL_late')
            for sel in recv:
                for t in TARGETS:
                    for p,anchors in ANCHORS.items():
                        if p[0]!=kind:continue
                        bounds=[]
                        for a in range(2):
                            # Worst case for any mixture of the stated donors.
                            z=stats[sel,a]; donors=[stats[f,a]for f in refs]
                            total=lambda row:sum(row[g] for g in anchors.split())
                            b=total(z); unit=min(map(total,donors))
                            assert unit>0
                            max_f=min(b/unit,1.)
                            r=max(row[t]/total(row)for row in donors)
                            imported=min(b*r,max_f*max(row[t]for row in donors))
                            t0=z[t];lb=max(0,t0-imported);ub=ratio(t0,1-max_f)
                            rows.append([sel,bins,kind,t,p,a,t0,b,unit,max_f,imported,ratio(imported,t0),ratio(t0,imported),lb,ub])
                            bounds.append((lb,ub))
                        (cl,ch),(kl,kh)=bounds
                        sens.append([sel,bins,kind,t,p,cl,ch,kl,kh,ratio(kl,ch),ratio(kh,cl)])
    dump(out/'mixture256.tsv','recipient bins donor gene anchor arm recipient_CPM anchor_CPM min_donor_anchor max_f max_import_CPM import_over_observed required_enrichment lower_intrinsic upper_intrinsic',rows)
    dump(out/'intrinsic256.tsv','recipient bins donor gene anchor lower_C upper_C lower_K upper_K fold_lower fold_upper',sens)
    dump(out/'modules256.tsv','population bins overlap module genes umi_C umi_K cpm_C cpm_K ratio supported up_among_supported',panel)
    dump(out/'pathway256.tsv','population bins overlap module gene umi_C umi_K cpm_C cpm_K det_C det_K ratio',ward)
if __name__=='__main__':main(Path(sys.argv[1]))
