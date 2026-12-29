"""Cross-system transcriptional comparison of C5 routing assumptions.
Run at repository root with original public counts and cycle 176/178 readers:
python3 path/to/carbon203.py OUTPUT
"""
from tissue176 import readtissue
from variant178 import counts as alleledata,labels as allelelabels,REGIONS
from general194 import *
def save(out,k,header,rows):
    write_table(out/(k+Path(__file__).stem[-3:]+'.tsv'),header,[[('NA' if not np.isfinite(t) else round(float(t),7)) if isinstance(t,(float,np.floating)) else t for t in r]for r in rows])
def panels():
    src=Path(__file__).parent/'plan203.md'
    assert digest(src)=='2b065fc3bcfa0bde04a0c3b6f7f179453f4af0768186e1967afadcaa4947a1ad'
    p={s.split(' · ')[0].split()[1]:s.split(' · ')[1].split()for s in src.read_text().splitlines()if s.startswith('- ')and not s.startswith('- claim')}
    p['odd3']=p['odd'][:3]
    return p
def groups(genes):
    for name,scope,v,ctrl,_ in readtissue(genes):
        ids=np.argsort(~ctrl,kind='stable')
        n=len(ctrl);m=sum(ctrl);w=diffmat(n,m)
        yield name,scope,{g:x[ids]for g,x in v.items()},w[0],w[1:n+1],w[n+1:],None
    names,raw=alleledata()
    for r in REGIONS:
        keep=np.array([s.startswith(r+'_')for s in names]);n=sum(keep)
        mut,male,w,ix=allelelabels(np.array(names)[keep])
        def unit(m):
            l=m&mut;c=m&~mut
            return l/l.sum()-c/c.sum()
        omit=[]
        for i in range(n):
            sel=np.arange(n)!=i
            if all(np.any(sel&m&k)for m in (male,~male)for k in (mut,~mut)):
                omit.append((unit(sel&male)+unit(sel&~male))/2)
        yield 'GSE215425-'+r,'count',{g:raw[g][keep]if g in raw else np.zeros(n)for g in genes},w[ix],np.stack(omit),w,np.stack([unit(male),unit(~male)])
def run(out):
    p=panels();genes=set(sum(p.values(),[]))|{'MUT'}
    report=[];values=[];cuts=[]
    for name,sig,a,w,o,t,sex in groups(genes):
        hits=[k for k in ('MMUT','MUT')if k in a and min(a[k])>0]
        alias=' '.join(hits)or 'none'
        if len(hits)==1:a['MMUT']=a[hits[0]]
        elif 'MMUT'in a:del a['MMUT']
        z={g:np.log2(x)for g,x in a.items()if min(x)>0}
        for g in sorted(genes):
            if g=='MUT':continue
            if g not in z:
                print(name,sig,'absent or zero',g);continue
            values.append([name,sig,g,alias if g=='MMUT'else g,min(a[g]),max(a[g]),2**(w@z[g])])
        for lhs,rhs in [('odd','matrix'),('odd','shared'),('odd3','matrix'),('odd3','shared'),
                        ('shared','matrix'),('ketone','matrix'),('synthetase','matrix'),
                        ('production','matrix'),('transport','matrix'),('production','synthetase')]:
            if not set(p[lhs]+p[rhs])<=z.keys():continue
            def summary(k,drop=None):
                return np.mean(np.stack([z[g] for g in p[k]if g!=drop]),axis=0)
            x=summary(lhs)-summary(rhs)
            f=w@x;loo=2**(o@x);perm=t@x
            lower=sum(w@(z[g]-summary(rhs))<0 for g in p[lhs])
            u=[2**(w@(summary(lhs,g)-summary(rhs,g)))for g in p[lhs]+p[rhs]]
            report.append([name,sig,lhs,rhs,alias,2**f,len(loo),min(loo),max(loo),min(u),max(u),lower,len(p[lhs]),sum(np.abs(perm)>=abs(f)-1e-10),len(t),*(2**(sex@x) if sex is not None else ['NA','NA'])])
            for g,v in zip(p[lhs]+p[rhs],u):cuts.append([name,sig,lhs,rhs,g,v])
    save(out,'genes','study scope gene match smallest largest gross_fold',values)
    save(out,'module','study scope lhs rhs mutase fold eligible_drops min_drop max_drop min_gene max_gene n_down components extreme permutations male female',report)
    save(out,'cuts','study scope lhs rhs omitted fold',cuts)
if __name__=='__main__':run(Path(sys.argv[1]))
