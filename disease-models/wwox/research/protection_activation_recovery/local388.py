"""Public P17 hippocampal nuclei: NUC OUT. Pooled, one library per arm.
Category calls do not use the outcomes. 'Other' retains ambiguous and unassigned nuclei.
"""
from immune388 import *
from terminal385 import read
from collections import Counter
blocks={'myeloid':'CX3CR1 HEXB CSF1R AIF1 ITGAM TYROBP P2RY12 TMEM119','astro':'ALDH1L1 AQP4 SOX9 SLC1A3','inhib':'GAD1 GAD2 SLC32A1 LHX6',
        'excit':'SLC17A7 CAMK2A SATB2 NEUROD6','oligo':'PLP1 MBP MOG SOX10','vascular':'CLDN5 FLT1 PECAM1 VWF','mural':'PDGFRB RGS5 CSPG4 ACTA2'}
targets='C3AR1 C3 C1QA TREM2 GABBR1 GABBR2 CD33 MERTK GRN AXL LPL CD68 CST7 AIF1'.split()
def main(q,out):
    gs,idx,a,ko,hist=read(q)
    def ix(s):return [idx[k]for k in s.split()]
    z=sum((s.split()for s in blocks.values()),[])+targets
    assert all(hist[k]==1 for k in z)
    um=a.sum(0)
    rows=[];joint=[]
    for minhits in [1,2,3]:
        h=np.stack([(a[ix(s)]>0).sum(0)>=minhits for s in blocks.values()])
        label=np.where(h.sum(0)==1,h.argmax(0),len(h))
        for arm,cond in [('control',~ko),('loss',ko)]:
            for j,name in enumerate([*blocks,'other','all']):
                w=cond if name=='all' else cond&(label==j)
                names=idx['C3AR1'],idx['GABBR1'],idx['GABBR2'],idx['C3']
                c,b1,b2,c3=a[list(names)][:,w]>0
                joint.append([minhits,arm,name,sum(w),int(sum(c)),int(sum(c&b1)),int(sum(c&b2)),int(sum(c&b1&b2)),int(sum(c&c3)),int(sum(b1&b2))])
                for k in targets:
                    v=a[idx[k],w]
                    rows.append([minhits,arm,name,k,len(v),um[w].sum(),int(sum(v>0)),v.sum(),v.max(initial=0),v.sum()*1e6/um[w].sum()if len(v)else np.nan])
    dump(out/'cell388.tsv','required arm group gene n umi positive count maximum cpm',rows)
    dump(out/'joint388.tsv','required arm group n c3ar1 with_b1 with_b2 with_both with_c3 b1b2',joint)
if __name__=='__main__':main(*map(Path,sys.argv[1:]))
