"""Public featureCounts, same study family, unverified pool linkage. No cross-omics pairing."""
from tools_vt import *
import fly_rna as fr
import numpy as np
from itertools import combinations

def main(d):
    detox=['GstD'+str(k) for k in range(1,12)]+['GstE'+str(k) for k in range(1,15)]+['GstO1','GstO2','GstO3','GstS1','GstT1','GstT2','GstT3','GstT4','GstZ1','GstZ2']
    genes='Gclc Gclm Gss1 Gss2 Trxr-1 Trxr-2 Trx-2 Grx1 Zw Pgd Cat Sod1 Sod2 Prx3 Prx5 Ggt-1 Shmt MsrA GlyT Eaat1 Eaat2 Gabat Wwox Gad1 VGAT VGlut elav nSyb Syt1 Csp Syn'.split()
    fr.genes=sorted(set(detox+genes))
    fr.panels={'synthetases':'Gss1 Gss2','ligase':'Gclc Gclm','GSTs':' '.join(detox),'TrxRs':'Trxr-1 Trxr-2','PPP':'Zw Pgd','sv':'nSyb Syt1 Csp Syn'}
    def collect(path,fields,rows):
        if path=='fly_inputs.tsv':
            assert list(tsv('../vesicle_reacidification/fly_inputs.tsv'))==[dict(zip(fields.split(),r))for r in rows]
            return
        assert path=='fly_units.tsv'
        write('fly_head_units',fields,rows)
    fr.save=collect
    a=fr.matrix(d)
    output=[];multi=[]
    for aa,bb,mode,bg in [('F','G','KD','LacZ'),('H','I','KD','AB42'),('J','K','gain','LacZ'),('L','M','gain','AB42')]:
        u,v=([k for k in a if k.startswith(j)] for j in (aa,bb))
        n,m=len(u),len(v)
        assert [n,m]==[4,3 if aa=='L' else 4]
        ix=np.array(list(combinations(range(n+m),n)))
        for method in ['size','all','sv']:
            panel=[]
            for g in fr.genes+list(fr.panels):
                z=np.array([a[t][g] for t in u+v])
                den=np.array([a[t][method]for t in u+v])
                header=[mode,bg,method,g,n,m,int(sum(z[:n])),int(sum(z[n:]))]
                if z.min()<=0:
                    output.append(header+[None]*5)
                    continue
                q=np.log2(z/den)
                effects=((n+m)*q[ix].mean(1)-q.sum())/m
                controls=q[n:];loss=q[:n]
                omit=[(np.delete(loss,i).mean() if i<n else loss.mean())-(controls.mean() if i<n else np.delete(controls,i-n).mean())for i in range(n+m)]
                out=header+[2**effects[0],2**min(omit),2**max(omit),len(ix),sum(abs(effects)>=abs(effects[0])-1e-10)]
                output.append(out)
                if method=='size' and g in genes+list(fr.panels):panel.append((g,abs(effects)))
            if panel:
                mx=np.max([p for g,p in panel],axis=0)
                for g,p in panel:multi.append([mode,bg,g,len(panel),len(p),sum(p>=p[0]-1e-10),sum(mx>=p[0]-1e-10)])
    write('fly_head_changes','experiment background denominator feature n_test n_reference raw_test raw_reference fold omit_min omit_max assignments as_extreme',output)
    write('fly_head_selection','experiment background feature eligible assignments as_extreme panel_extreme',multi)
if __name__=='__main__':main(Path(sys.argv[1]))
