"""Technical checks, all six public hESC cultures. Run after read_analysis.py."""
import csv,math,sys,hashlib
from itertools import permutations
from pathlib import Path
import numpy as np
from read_analysis import ids,tots,runs,load,targets
from compare_guides import writer

def rows(path):
    with open(path) as f:return list(csv.DictReader(f,delimiter='\t'))

def center(M):
    L=np.log2(M)
    return L-np.median(L,axis=0)[None,:]-np.median(L-np.median(L,axis=0)[None,:],axis=1)[:,None]

def validate(d):
    w=writer('run_check','panel id reads bases conflicts sites genes matched high')
    for s in Path('read.sha256').read_text().splitlines():
        h,f=s.split()
        assert hashlib.sha256((d/f).read_bytes()).hexdigest()==h
    allrows={}
    for tag in ['accepted','cds','strict']:
        a=load(d,tag,[])
        allrows[tag]=a
        for line in runs:
            k=line['run_accession']
            j=ids.index(k)
            D=(d/f'{k}.{tag}.counts').read_text().splitlines()
            n,b,c=map(int,D[0].split()[1:])
            assert n==int(line['read_count']) and b==int(line['base_count'])
            observed={l.split()[0] for l in D[1:]}
            assert len(observed)==len(D)-1
            assert {l for l in a if ":" in l}=={l for l in observed if ":" in l}
            genes=[g for g in a if ':' not in g]
            assert all(a[t][1,j]<=a[t][0,j] for t in a)
            assert all(a[t][0,j]<=a[t.split(':')[0]][0,j] for t in a if ':' in t and a[t][0,j])
            w([tag,k,n,b,c,len(a)-len(genes),len(observed.intersection(genes)),*sum(a[g][:,j] for g in genes)])
    return allrows

def compare(Z):
    # Compare sample shape across acquisition methods without presuming faithful naming.
    I=[r for r in rows('input_panel.tsv') if r['model']=='organoid']
    assert [r['group'] for r in I]==['WT']*2+['KO']*4
    w=writer('identity','mode floor features best next given group_consistent order')
    for j in [0,1]:
        for floor in [10,20,50,100]:
            a=Z['accepted']
            G=sorted(g for g in a if g in I[0] and g in targets.genes and min(a[g][j])>=floor and all(float(r[g])>0 for r in I))
            A=center(np.array([a[g][j] for g in G],float))
            B=center(np.array([[float(r[g]) for r in I] for g in G]))
            M=np.mean(np.abs(A[:,:,None]-B[:,None,:]),axis=0)
            assigned=lambda P:np.mean([M[n,v] for n,v in enumerate(P)])
            results=sorted((assigned(P),P) for P in permutations(range(6)))
            sc,best=results[0]
            w([('all','Q20')[j],floor,len(G),round(sc,6),round(results[1][0],6),round(assigned(range(6)),6),int(set(best[:2])=={0,1}),','.join(I[i]['sample'] for i in best)])
    w=writer('site_direction','gene min_per_run n_sites n_below n_above median lowest highest')
    for g in sorted(targets.genes):
        for floor in [10,20,50]:
            effects=[]
            for key,counts in Z['accepted'].items():
                if key.startswith(g+':') and min(counts[1])>=floor:
                    values=np.log2(counts[1]/tots)
                    effects.append(2**(values[2:].mean()-values[:2].mean()))
            if effects:
                w([g,floor,len(effects),sum(x<1 for x in effects),sum(x>1 for x in effects),*np.round([np.median(effects),min(effects),max(effects)],6)])

if __name__=='__main__':compare(validate(Path(sys.argv[1])))
