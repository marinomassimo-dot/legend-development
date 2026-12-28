"""Public WWOX RNA. Reuse the frozen cell assignment and extend the panel."""
import sys
from pathlib import Path
import numpy as np
P=Path(__file__).parent
sys.path.insert(0,str(P.parent/'gsh_entry'))
import entry as e

e.P=P
e.genes="""Slc13a3 Slc22a8 Slc22a6 Slc13a2 Slc13a5 Slc15a2 Slc7a11 Gss Gclc Abcc1
Atp1a2 Atp1b2 Lrrc8a Lrrc8d Slc1a2 Slc1a3 Slc1a4 Slc25a39""".split()
modes=['final','depth','noTtr','balance','strict','noPlex','subtract','noPep','matchPep','noPepTtr','min5','noReact']
def strata(data,cell,mode):
    d,m,h=data
    bins=e_orig(data,cell,mode if mode in modes[:7] else 'final')
    out={}
    for k,I in bins.items():
        for i in I:
            if mode in ('noPep','noPepTtr') and m['Slc15a2'][i]>0:continue
            if mode=='min5' and h['ast'][i]+h['alt'][i]<5:continue
            if mode=='noReact' and h['react'][i]>0:continue
            suffix=()
            if mode=='matchPep':suffix=(m['Slc15a2'][i]>0,)
            if mode=='noPepTtr':suffix=(m['Ttr'][i]>0,)
            out.setdefault(k+suffix,[]).append(i)
    return out
e_orig=e.strata
e.strata=strata

def localize(arms):
    for arm,(d,m,h) in enumerate(arms):
        astro=np.zeros(len(d),bool)
        for I in strata((d,m,h),'ast','final').values():astro[I]=True
        groups=dict(all=d>0,vascular=h['vas']>=2,plexus=h['pl']>=2,
                    astro=astro,oligo=h['ol']>=2,exc=h['ex']>=2,
                    inhib=h['inh']>=2,immune=h['im']>=2,ast_noPep=astro&(m['Slc15a2']==0))
        for name,mask in groups.items():
            for gene in e.genes[:6]:
                x=m[gene][mask]
                yield ['control' if arm==0 else 'loss',name,gene,len(x),int(d[mask].sum()),int(x.sum()),
                       int((x>0).sum()),int((x>=2).sum()),int(np.sum((x>0)&(m['Slc15a2'][mask]>0)))]
if __name__=='__main__':
    root=Path(sys.argv[1])
    files=[]
    arms=[e.read(root,arm,files) for arm in ['ctrl','ko']]
    e.save('matched','gate model gene bins mass nC nK uC uK hitC hitK totalC totalK ratio omitMin omitMax finite',
           [r for cell in ['ast','ex'] for mode in (modes if cell=='ast' else modes[:4]) for r in e.compare(arms,cell,mode)])
    e.save('localization','group compartment gene n depth UMI hit multi withSlc15a2',localize(arms))
    e.human(root,files)
    e.save('inputs','file sha256',files)
