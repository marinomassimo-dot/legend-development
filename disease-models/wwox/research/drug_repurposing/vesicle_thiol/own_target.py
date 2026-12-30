"""VT54. Self-target RNA calibration on VT52 matched support and alternatives."""
from path_test import names,feature,load,write,Path,sys,np,defaultdict,combinations

def main(c):
    z=np.load(c/'all_inh.npz')
    label=z['names'][z['tag']]
    mask=(z['sub'][z['cat'][:,3]]=='052 Pvalb Gaba')&z['cx']&z['inh']
    j=mask&np.isin(label,names+['Non_target','Safe_target'])
    dep=z['dep'][j];labels=label[j];litter=z['lit'][j]
    data=np.column_stack([z[g][j] for g in names])
    scaled=data*1e6/dep[:,None]
    direct=[];shared=[];support=[]
    for bins in [5,1,10]:
        bands=np.quantile(z['dep'][mask],np.arange(1,bins)/bins)
        strata=np.column_stack([z['cat'][j],np.searchsorted(bands,dep)])
        groups=defaultdict(list)
        for i,k in enumerate(strata):groups[tuple(k)].append(i)
        valid=[]
        for k,idx in groups.items():
            idx=np.array(idx);v=labels[idx]
            sets=[idx[v==g]for g in names+['Non_target','Safe_target']]
            if min(len(x)for x in sets[-2:])==0:continue
            assert np.unique(litter[idx]).size==1
            valid.append((litter[idx[0]],sets))
        _,m=feature(z,bins)
        for gene_idx,g in enumerate(names):
            matched=[(li,[sets[gene_idx],*sets[-2:]])for li,sets in valid if len(sets[gene_idx])]
            nprofiles=[sum(len(sets[r])for li,sets in matched)for r in range(3)]
            umis=[sum(data[sets[r],gene_idx].sum()for li,sets in matched)for r in range(3)]
            li=sorted(set(l for l,_ in matched))
            w=np.zeros(len(li));a=np.zeros((len(li),3,5))
            for l,sets in matched:
                h=li.index(l)
                weight=min(map(len,sets))
                w[h]+=weight
                a[h]+=weight*np.array([scaled[x].mean(0) for x in sets])
            assert (w==m[gene_idx]).all()
            support.append([bins,g,len(matched),len(li),sum(w),*nprofiles,*umis])
            for mode in ['mass','litter']:
                q=a if mode=='mass' else a/w[:,None,None]
                y=q.sum(0)
                den=y[1:].mean(0)
                assert np.all(den>0)
                fold=y[0]/den
                test=y[0, gene_idx]
                other=np.delete(fold,gene_idx)
                alt=y[None,:,:]-q
                check=alt[:,0,gene_idx]/alt[:,1:,gene_idx].mean(1)
                direct.append([bins,mode,g,*fold,test/y[1,gene_idx],test/y[2,gene_idx],fold[gene_idx],
                               1+sum(other<fold[gene_idx]),np.min(other),min(check),max(check)])
        for i,k in combinations(range(5),2):
            subset=[(l,[s[i],s[k],*s[-2:]])for l,s in valid if len(s[i])and len(s[k])]
            wt=[min(map(len,s))for l,s in subset]
            if not wt:
                shared.append([bins,names[i],names[k],0,0,0,*[None]*6]);continue
            h=sum(t*np.array([scaled[x].mean(0)for x in s])for (l,s),t in zip(subset,wt))
            values=[]
            for g,r in [(i,0),(k,1)]:
                values.extend([h[r,g]/sum(wt),h[1-r,g]/sum(wt),h[2:,g].mean()/sum(wt)])
            shared.append([bins,names[i],names[k],len(subset),len(set(l for l,_ in subset)),sum(wt),*values])
    write('own_support','bands guide_label strata litters mass label_profiles NT_profiles ST_profiles label_UMI NT_UMI ST_UMI',support)
    write('own_target','bands weight label '+' '.join(names)+' self_NT self_ST self_pooled own_rank lowest_other omit_low omit_high',direct)
    write('own_shared','bands label_i label_j joint_strata litters mass i_own i_cross i_control j_own j_cross j_control',shared)
if __name__=='__main__':main(Path(sys.argv[1]))
