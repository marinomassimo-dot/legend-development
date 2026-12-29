"""Descriptive within-tag coherence, separate mean shifts from deviations.
Run from project root, python3 covariation240.py OUT
"""
from shared240 import *
def main(out):
    cols,x=counts()
    tags,cb=tagsets(cols)
    rows=[]
    for group,reg in [(tags,REGIONS[:3]),(cb,REGIONS)]:
        jj=design(cols,group,reg)
        g,s,w,j=labels(['CTX_'+t for t in group])
        v={k:np.log2(x[k][jj])for k in sorted(set(' '.join(pairs).replace('/',' ').split())-{'AS'}|set('ALDH1L1 AQP4 SOX9 HEPACAM GJB6 ALDOC SLC1A3 GLUL'.split()))}
        v['AS']=np.mean([v[k]for k in 'ALDH1L1 AQP4 SOX9 HEPACAM'.split()],0)
        v['AS2']=np.mean([v[k]for k in 'ALDOC SLC1A3 GLUL'.split()],0)
        def pair(k):
            a,b=k.split('/')
            return v[a]-v[b]
        for ref in ['GJA1/AS','GJA1/GJB6','GJB6/AS','GJA1/AS2','GJB6/AS2']:
            for endpoint in pairs+['SLC1A2/AS2','ATP1A2/AS2']:
                if endpoint==ref:continue
                for mode in ('region','region_by_genotype','region_by_both'):
                    levels={'region':np.zeros(len(g)),'region_by_genotype':g,'region_by_both':2*g+s}[mode]
                    def cor(i):
                        take=np.arange(len(g))!=i
                        def residual(t):
                            z=pair(t)[:,take]
                            z-=z.mean(0)
                            l=levels[take]
                            for val in np.unique(l):
                                z[:,l==val]-=z[:,l==val].mean(1,keepdims=True)
                            return z.ravel()
                        return np.corrcoef(residual(ref),residual(endpoint))[0,1]
                    om=[cor(i)for i in range(len(g))]
                    rows.append([len(group),ref,endpoint,mode,(len(reg)-1)*(len(g)-len(set(levels))),cor(-1),min(om),max(om)])
    save(out,'coherence','tags reference paired mode residual_dimensions r omit_low omit_high',rows)
if __name__=='__main__':main(Path(sys.argv[1]))
