"""Cross-study challenge. Let alternative transcript classes have different mixtures."""
from neighborhood import *
from itertools import product
def run(root,cache):
    groups,ref=reference(cache/'ref',True)
    tx=coding(root)
    incl={i['name'].split('.')[0]:int(i['C']) for i in read('refseq.tsv')}
    p=read('pure_series.tsv');meta=read('pure.tsv')
    sv={g:[v['sample'] for v in meta if v['context']==g]for g in groups}
    weights={}
    for s,isC in [('Cplus',1),('skip',0)]:
        prof=np.array([sum(float(r['FPKM'])for r in p if r['sample']in sv[g] and incl[r['transcript']]==isC)/len(sv[g]) for g in groups])
        weights[s]=prof/prof.sum()
    lengths={g['transcript']:int(g['length']) for g in read('a1_paths.tsv')if g['species']=='mouse'}
    save('class_weights.tsv','side '+' '.join(groups),[[k,*v]for k,v in weights.items()]+[['total',*ref['Atp6v0a1']]])
    sides=[];pred=[];picked=[]
    for acc,sites in [('GSE158681',['Syn_H','Nestin_H','global_H']),('GSE158682',['Syn_C'])]:
        m,names=table(root,acc,tx)
        for site in sites:
            samples=[r['sample'] for r in read('a1_tpm.tsv') if r['group']==site and r['category']=='total']
            c=[names.index(n) for n in samples if 'Ctrl' in n or n.startswith('WT')]
            k=[names.index(n) for n in samples if 'KO' in n]
            # Do not filter by loss expression. Geometric controls with a zero after loss count as a zero ratio.
            whole,_=make(m,{g:h[1] for g,h in ref.items()},c,k)
            whole=[v for v in whole if v[0]not in genes]
            g=[v[0]for v in whole];a=np.stack([ref[t]for t in g])
            v=np.array([r[2:]for r in whole])
            fold=2**v[:,-1];base={};calc={}
            for s,weight in weights.items():
                target=[r['transcript']for r in read('a1_paths.tsv') if r['species']=='mouse' and r['C']==('C'if s=='Cplus' else 'skip')]
                y=sum(m['Atp6v0a1'][t][1] for t in target)
                l=sum(lengths[t]*m['Atp6v0a1'][t][1][c].sum() for t in target)/y[c].sum()
                b=y[c].mean();actual=omit(y,(c,k))[2]
                base[s]=actual
                d=np.sqrt(np.sum((np.sqrt(a)-np.sqrt(weight))**2,axis=1)/2)
                for mode in ('profile','plus'):
                    total=d/.1
                    if mode=='plus':total=np.sqrt(total**2+np.log2(v[:,0]/b)**2+np.log2(v[:,1]/l)**2)
                    order=np.argsort(total,kind='stable')
                    for n in [20,50,100]:
                        ids=order[:n]
                        h=fold[ids];med=np.median(h)
                        calc[s,mode,n]=med
                        sides.append([site,s,mode,n,b,l,actual,med,actual/med,sum(h<=actual),sum(h==0),np.median(d[ids]),np.max(d[ids]),np.median(v[ids,0]),np.median(v[ids,1]),np.median(a[ids,1])])
                        if n==20:
                            for i in ids:picked.append([site,s,mode,g[i],v[i,0],v[i,1],a[i,1],d[i],fold[i]])
            for mode,n in product(('profile','plus'),[20,50,100]):
                obs=base['Cplus']/base['skip'];est=calc['Cplus',mode,n]/calc['skip',mode,n]
                pred.append([site,mode,n,obs,est,obs/est])
    save('split.tsv','site side method n TPM length observed median residual lower_equal zeros med_H max_H med_TPM med_length med_neuron',sides)
    save('split_nearest.tsv','site side method gene TPM length neuron H fold',picked)
    save('split_prediction.tsv','site mode n odds_obs odds_est odds_residual',pred)
if __name__=='__main__':run(*map(Path,sys.argv[1:]))
