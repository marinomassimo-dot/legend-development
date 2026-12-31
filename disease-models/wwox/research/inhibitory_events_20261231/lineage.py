"""Challenge lineage attribution. Candidate comparisons are descriptive, no gene-exchangeability assumption."""
from capture import *
extras='Vip Reln Penk Cck Pvalb Sst Tac1 Lhx6 Erbb4 Nxph1 Lamp5 Pde1a Npy Snap25 Syt1 Syn1 Rbfox3 Dcx Sox11'
def code(*terms):
    v=0
    for z in terms:v=2*v+(z>0).astype(int)
    return v
def masks(H,L):
    excite=H(A['Exc']+' '+B['Exc']);inh=H(A['Inh']+' '+B['Inh'])
    pan=H('Snap25 Syt1 Syn1 Rbfox3');glia=H(A['Astro']+' '+B['Astro'])
    olig=H(A['Oligo']+' '+B['Oligo'])
    react4=H(react);sub=code(H('Pvalb'),H('Sst'),H('Vip'),H('Reln'))
    for c in ('Astro','Inh'):
        m=L==c
        yield c,'anchor',m,code(react4)
        yield c,'exact',m,code(react4,inh,excite,pan,olig,glia)
        yield c,'match_state',m,code(react4,H('Dcx Sox11'),H('Pvalb'),H('Sst'),H('Gfap'),H('Slc1a2'))
    m=L=='Astro'
    yield 'Astro','no_inh',m&(inh==0),code(react4)
    yield 'Astro','no_EI',m&(inh+excite==0),code(react4)
    yield 'Astro','no_neuron',m&(inh+excite+pan==0),code(react4)
    yield 'Astro','no_neuron_oligo',m&(inh+excite+pan+olig==0),code(react4)
    yield 'Astro','strong',m&(glia>=5),code(react4)
    yield 'Astro','no_reactive',m&(react4==0),code(excite,inh)
    yield 'Astro','both_panels',m&(H(A['Astro'])>=2)&(H(B['Astro'])>=2),code(react4)
    m=L=='Inh'
    yield 'Inh','four',m,sub
    yield 'Inh','four_state',m,sub*2+code(H('Dcx Sox11'))
    yield 'Inh','four_lineage',m,sub*4+code(glia,excite)
    yield 'Inh','no_astro',m&(glia==0),sub
    yield 'Inh','exclusive',m&(glia+olig+excite==0),sub
    yield 'Inh','Gad',m&(H('Gad1 Gad2 Slc32a1')>=2),sub
    yield 'Inh','both_panels',m&(H(A['Inh'])>=2)&(H(B['Inh'])>=2),sub
    for label in ('Pvalb','Sst','Vip','Reln','Lhx6','Cck'):
        yield 'Inh',label,m&(H(label)>0),code(H('Dcx Sox11'))
    yield 'Inh','neither',m&(H('Pvalb Sst')==0),code(H('Dcx Sox11'))
def decomposition(d,X,L,g):
    for end in ['SLC6A1','SLC6A11','GJA1']:
        for method in ('nuclei','library'):
            obs=[]
            for c in sorted(set(L)):
                v=[]
                for b in (0,1):
                    mask=g==b;sel=(L==c)&mask
                    weight=(sel.sum()/mask.sum()if method=='nuclei'else d[sel].sum()/d[mask].sum())
                    mean=(np.mean(1e6*X[end][sel]/d[sel]) if method=='nuclei'else 1e6*X[end][sel].sum()/d[sel].sum()) if sel.any() else 0
                    v.append((weight,mean))
                (a,x),(b,y)=v
                mix=(b-a)*(x+y)/2;within=(y-x)*(a+b)/2
                assert abs(mix+within-(b*y-a*x))<1e-8
                obs.append(dict(gene=end,method=method,cls=c,wt_share=a,ko_share=b,wt_mean=x,ko_mean=y,
                    mix=mix,within=within,total=b*y-a*x,wtmix=(b-a)*x,komix=(b-a)*y))
            for col in ('wt_share','ko_share'):assert abs(sum(o[col]for o in obs)-1)<1e-9
            yield from obs
def controls(genes,z,g,d,w,ref,queries=('SLC6A1','SLC6A11','GJA1')):
    excluded=set(' '.join([*A.values(),*B.values(),extended,*targets,extras]).upper().split())
    mean=[];freq=[];cv=[]
    for b in (0,1):
        m=(w>0)&(g==b);wt=w[m]/w[m].sum();v=z[:,m]
        rate=v@(wt*1e6/d[m]);hit=(v>0)@wt
        rms=np.sqrt(v.multiply(v)@(wt*(1e6/d[m])**2))
        mean.append(rate);freq.append(hit);cv.append(np.sqrt(np.maximum(0,(rms/np.maximum(rate,1e-12))**2-1)))
    for u in queries:
        i=genes.index(u)
        for tag in ('pooled','control'):
            avg=lambda q: q[0] if tag=='control'else (q[0]+q[1])/2
            feat=np.stack([avg(mean),avg(freq),avg(cv)])
            valid=(feat.min(0)>0)&(mean[0]>0)&np.array([k not in excluded for k in genes])
            dst=np.linalg.norm(np.log(np.maximum(1e-12,feat)/feat[:,i:i+1]),axis=0)
            valid=[j for j in np.argsort(dst,kind='stable')if valid[j]][:100]
            for j in [i,*valid]:
                yield dict(cls=ref,endpoint=u,match=tag,gene=genes[j],dist=dst[j],wt=mean[0][j],ko=mean[1][j],
                           rate=feat[0,j],hit=feat[1,j],cv=feat[2,j],fold=mean[1][j]/mean[0][j])
def run(src,out):
    genes,z,g=load(src);d,X,h=arrays(genes,z)
    for k in extras.upper().split():
        if k not in X:X[k]=z[genes.index(k)].toarray().ravel()
    L=dict(assign(h))['AB3'];comp=list(decomposition(d,X,L,g));data=[];ctr=[]
    for c,gate,m,state in masks(h,L):
        if not m.any():continue
        for bins in [1,5,10]:
            a,w,t=weights(m,d,g,bins,state)
            if not t:continue
            if gate=='anchor'and bins==5:ctr.extend(controls(genes,z,g,d,w,c))
            for k in ['SLC6A1','SLC6A11','GJA1','GJB6','MAOB']:
                results=[stats(X[k],d,(g==j)&(w>0),w) for j in (0,1)]
                data.append(dict(cls=c,gate=gate,gene=k,bins=bins,ctrl_total=int((m&~g).sum()),ko_total=int((m&g).sum()),weight=t,
                                 **combine(*results,['hit','positive','cpm'])))
    for name,q in [('contrast',data),('components',comp),('comparators',ctr)]:dump(out/('lineage_'+name+'.tsv'),[serial(r)for r in q])
if __name__=='__main__':run(Path(sys.argv[1]),Path(sys.argv[2]))
