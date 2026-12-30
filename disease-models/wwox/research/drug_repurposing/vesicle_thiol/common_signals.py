"""One shared feature per target across polarities within ten seconds, before genotype contrast."""
from tools_vt import *
from ion_effects import test, groups,sample
from peaks import cor
import numpy as np
from itertools import product

def main(d):
    samples=sample(d)
    terms=load('substrate_peak_areas.tsv','mode ion peak assay')
    kept=[r for r in tsv('substrate_peak_qc.tsv') if r['pass']=='1']
    keys=sorted({k[3] for k in terms if 'Exp'in k[3]})
    assert len(keys)==40
    labels=[samples[n] for n in keys]
    paired={};match=[]
    for tag in sorted({i['ion'] for i in kept}):
        f,g=([i for i in kept if i['mode']==mode and i['ion']==tag] for mode in ('neg','pos'))
        ok=[(i,j)for i,j in product(f,g) if abs(float(i['rt'])-float(j['rt']))<=10]
        if len(ok)!=1:continue
        i,j=ok[0]
        paired[tag]=[i['peak'],j['peak']]
        match.append([tag,i['rt'],j['rt'],i['peak'],j['peak']])
    def vec(tag,mode,window):
        j=paired[tag][int(mode=='pos')]
        return np.array([float(terms[mode,tag,j,n][window]) for n in keys])
    cross=[];results=[]
    assert 'GSH' in paired
    subsets=[(p,b,*groups(labels,p,b)) for p,b in product(['KD','gain'],['LacZ','AB42'])]
    for tag in paired:
        u,v=vec(tag,'neg','area'),vec(tag,'pos','area')
        cross.append([tag,cor(u,v),*[cor(u[np.r_[x,y]],v[np.r_[x,y]]) for _,_,x,y in subsets]])
        for mode,window in product(['neg','pos'],['area','mass2','mass10','width6','width15']):
            a=vec(tag,mode,window)
            for name in ['self','GSH_over']:
                if name=='GSH_over' and tag=='GSH':continue
                q=a if name=='self' else np.divide(vec('GSH',mode,window),a,out=np.full_like(a,np.nan),where=a>0)
                for p,b,x,y in subsets:
                    z=test(q,x,y) if np.isfinite(q[np.r_[x,y]]).all() else [None]*6
                    results.append([mode,tag,name,window,p,b,*z])
    write('substrate_effects','mode tag question window contrast background fold omit_min omit_max allocations as_extreme median',results)
    write('substrate_agreement','tag all KD_LacZ KD_AB42 gain_LacZ gain_AB42',cross)
    write('substrate_overlap','tag neg_sec pos_sec neg_peak pos_peak',match)
if __name__=='__main__':main(Path(sys.argv[1]))
