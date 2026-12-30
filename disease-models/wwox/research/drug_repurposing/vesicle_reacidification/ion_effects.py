"""Explore relative areas within mode. Ratios of signals are not molar ratios."""
from assign import *
import itertools
def test(x,a,b):
    if min(x[np.r_[a,b]])<=0:return [np.nan]*6
    v=np.log2(x[np.r_[a,b]])
    assert len(b)==len(a)==5
    i=np.array(list(itertools.combinations(range(10),5)))
    t=2*(v.mean()-v[i].mean(1));d=t[0]
    loo=[factor(x,np.delete(a,k),b) for k in range(5)]+[factor(x,a,np.delete(b,k)) for k in range(5)]
    return [2**d,2**min(loo),2**max(loo),len(t),sum(abs(t)>=abs(d)-1.e-10),2**(np.median(v[5:])-np.median(v[:5]))]
def main(d):
    samples=sample(d)
    terms=table(Path('peak_areas.tsv'));results=[];cross=[];vectors={}
    for pol in ['neg','pos']:
        names=[k for k in mapping(d,pol) if 'Exp' in k]
        assert len(names)==40
        names.sort()
        labels=[samples[n] for n in names]
        u={r['ion']:{i['assay']:i for i in terms if i['mode']==pol and i['peak']=='1' and i['ion']==r['ion']} for r in terms if r['mode']==pol and r['peak']=='1'}
        for mode in ['area','mass2','mass10','width6','width15','TIC']:
            x={k.split('_')[0]:np.array([float(v[n]['area' if mode=='TIC' else mode])/(float(v[n]['TIC']) if mode=='TIC' else 1) for n in names]) for k,v in u.items() if k.endswith('_1')}
            for comb in ['ATP/ADP','ATP/AMP','ADP/AMP','Glu/Gln','Aminobutyrate/Glu','PArg/Arg']:
                a,b=comb.split('/')
                if a in x and b in x and np.all(x[b]>0):x[comb]=x[a]/x[b]
            for k,y in x.items():
                if mode=='area':vectors[pol,k]=y
                for bg in ['LacZ','AB42']:
                    for v in ['KD','gain']:
                        a,b=groups(labels,v,bg)
                        results.append([pol,k,mode,v,bg,*test(y,a,b)])
    for pol,k in vectors:
        if pol=='neg' and ('pos',k) in vectors:
            x,y=vectors[pol,k],vectors['pos',k]
            cross.append([k,len(x),cor(x,y),*[cor(x[i:i+10],y[i:i+10]) for i in range(0,40,10)]])
    save('ion_effects.tsv','mode feature window perturbation background fold drop_min drop_max allocations as_extreme median_fold',results)
    save('ion_cross.tsv','feature samples overall KD_LacZ KD_AB42 gain_LacZ gain_AB42',cross)
if __name__=='__main__':main(Path(sys.argv[1]))
