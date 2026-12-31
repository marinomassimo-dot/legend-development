"""Public tissue inputs as for net364.py. CACHE OUT from data checkout."""
from net364 import prep,t,np,sys,csv,Path
import itertools

def sources(s,genes):
    for k,r in prep(s):
        y={g:r.get(g,np.zeros(6)) for g in genes}
        yield 'GSE171765',k,y,np.array([1.,1,1,-1,-1,-1])/3,np.zeros(6,int)
    for name,k,y,mat,w,sex in t.sources(genes):
        yield name,k,y,w,sex

def main(s,out):
    base=['TTR','FOLR1','AQP1']
    genes=['SLC13A4','SLC26A2','PAPSS1','PAPSS2','ABCC8','TRPM4','KCNJ11']
    with (out/'supply365.tsv').open('w',newline='')as f:
        write=csv.writer(f,delimiter='\t',lineterminator='\n').writerow
        write('study scope target divisor reference_min mutant_min ratio leave_min leave_max ref_groups mutant_groups'.split())
        for name,k,y,w,sex in sources(s,genes+base):
            weights=[w]
            for i in range(len(w)):
                mask=(sex==sex[i])&(np.sign(w)==np.sign(w[i]))
                n=mask.sum()
                if n==1:continue
                q=w.copy();q[mask]*=n/(n-1);q[i]=0;weights.append(q)
            weights=np.stack(weights)
            assert np.allclose(weights.sum(1),0)
            for gene in genes:
                z=y[gene]
                for group in [[a]for a in base]+[base,['KCNJ11'],['ABCC8']]:
                    if gene in group:continue
                    a=np.stack([y[h] for h in group])
                    if z.min()<=0 or a.min()<=0:continue
                    r=np.log2(z)-np.log2(a).mean(0)
                    value=2**(weights@r)
                    write([name,k,gene,'+'.join(group),*np.round([z[w<0].min(),z[w>0].min(),value[0],value[1:].min(),value[1:].max()],7),sum(w<0),sum(w>0)])
if __name__=='__main__':main(*map(Path,sys.argv[1:]))
