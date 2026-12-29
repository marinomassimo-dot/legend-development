"""One P17 hippocampal pool per group. No independent-animal inference."""
from pathlib import Path
import numpy as np,sys,csv,hashlib
P=Path(__file__).resolve().parent
sys.path.insert(0,str(P.parent/'astro_carbon'))
import feedback as f
genes="""Gpt2 Gpt Glud1 Got1 Got2 Slc25a12 Slc25a13 Slc25a18 Slc25a22 Pcx Mpc1 Mpc2 Glul Gls Atp1a2 Slc1a2 Slc1a3 Slc7a10 Slc3a2 Srr Slc1a4 Slc1a5 Slc38a1 Slc38a2 Slc38a3 Slc38a5 Phgdh Glud1 Grin1 Grin2a Grin2b Cs Mdh2 Aco2 Pdha1 Idh3a Ampd1 Ampd2 Ampd3 Adss Adssl1 Adsl Fh1""".split()
genes=sorted(set(genes))
F=Path(sys.argv[1])
for row in csv.DictReader(open(P.parent/'astro_carbon/inputs.tsv'),delimiter='\t'):
    if row['file'].startswith('GSE158684'):
        assert hashlib.sha256((F/'geo/GSE158684'/row['file']).read_bytes()).hexdigest()==row['sha256']
assert not (set(genes)&set(sum(f.st.stages(F).values(),[])))
f.st.test=sorted(set(genes+f.st.test))
arms=f.st.prepare(F)
def val(x):return round(float(x),5) if np.isfinite(x) else 'NA'
def ratio(x,y):return x/y if y else np.nan
rows=[]
for cell in ['astro','ex','inh']:
 for policy in ['full','clean','wide','basic','noTtr']:
    sets=[f.gate(*a,cell,policy) for a in arms]
    n=[int(i.sum()) for i,_ in sets]
    if min(n)<3:continue
    y=np.repeat([0,1],n)
    w,imb=f.overlap(np.concatenate([x[i] for i,x in sets]),y)
    ess=1/(w**2).sum(axis=1)
    def get(g):
        return np.concatenate([((d-m['Ttr']) if g=='depth' else m[g])[i] for (d,m,h),(i,x) in zip(arms,sets)])
    axes={'depth':get('depth'),'matrix':sum(get(g) for g in 'Cs Mdh2 Aco2 Pdha1 Idh3a'.split()),'Gpt2':get('Gpt2')}
    for g in genes:
        z=get(g);counts=[int(z[y==k].sum()) for k in (0,1)]
        for label,den in axes.items():
            if label==g:continue
            u=w@z;d=w@den
            if min(d)<=0:continue
            est=u/d
            alt=[]
            for k in (0,1):
                sub=(y==k)&(d[k]>w[k]*den+1e-10)
                a1=(u[k]-w[k,sub]*z[sub])/(d[k]-w[k,sub]*den[sub])
                if k:alt.extend(a1/est[0] if est[0]>0 else [])
                else:alt.extend(est[1]/a1[a1>1e-10])
            rows.append([cell,policy,g,label,*n,*map(val,ess),val(imb),*counts,*map(val,est*(1e6 if label=='depth' else 1)),val(ratio(est[1],est[0])),val(min(alt,default=np.nan)),val(max(alt,default=np.nan)),len(alt),*map(val,np.max(w*z,axis=1)/np.maximum(u,1e-10)),*[int(((get('Gpt2')>0)&(z>0)&(y==k)).sum()) for k in (0,1)]])
with (P/'nuclei.tsv').open('w') as stream:
    out=csv.writer(stream,delimiter='\t',lineterminator='\n')
    out.writerow('cell gate gene denominator nC nK effC effK imbalance umiC umiK rateC rateK ratio omitLo omitHi nFinite peakC peakK coGptC coGptK'.split());out.writerows(rows)
# Conditional expectation if the two detections were independent within depth bins.
# A descriptive co-detection check only, no nucleus-level tests of genotype.
with (P/'coincidence.tsv').open('w') as stream:
    out=csv.writer(stream,delimiter='\t',lineterminator='\n')
    out.writerow('cell gate arm octave_divisions n gpt2 glud1 both expected overlap_ratio'.split())
    for cell in ['astro','ex','inh']:
        for policy in ['full','clean','wide']:
            for label,(d,m,h) in zip(['C','K'],arms):
                take,_=f.gate(d,m,h,cell,policy)
                if not take.any():continue
                a,b=(m[g][take]>0 for g in ['Gpt2','Glud1'])
                joint=int((a&b).sum())
                for scale in [1,2,4]:
                    bins=np.floor(scale*np.log2((d-m['Ttr'])[take]/500))
                    exp=sum(a[bins==k].sum()*b[bins==k].mean() for k in set(bins))
                    out.writerow([cell,policy,label,scale,len(a),a.sum(),b.sum(),joint,val(exp),val(ratio(joint,exp))])
