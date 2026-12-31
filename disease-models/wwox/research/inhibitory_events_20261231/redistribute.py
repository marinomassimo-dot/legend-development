"""Worst-case transfers of estimated exposure within gene, not alignments or error rates."""
from choices import rows
from ordinals import save
from pathlib import Path
from statistics import geometric_mean as gm
import gzip,sys,collections
def main(ref):
    aa='ENSMUST00000025338.15'
    bb='ENSMUST00000172792.7'
    jj=['ENSMUST00000174456.7','ENSMUST00000172789.1']
    role={aa:'A',bb:'B',**{k:'J'for k in jj}}
    dna={}
    with gzip.open(next(ref.glob('Mus*cdna*.gz')),'rt')as f:
        for l in f:
            if l.startswith('>'):
                k=l[1:].split()[0]if 'gene_symbol:Gabbr1 'in l else None
            elif k:dna[k]=dna.get(k,'')+l.strip()
    assert len(dna)==11
    result=[]
    for n in (31,50,75):
        rc=str.maketrans('ACGT','TGCA')
        own=collections.defaultdict(set)
        for k,seq in dna.items():
            for i in range(len(seq)+1-n):
                w=seq[i:i+n]
                own[w].add(k);own[w.translate(rc)[::-1]].add(k)
        for k,label in role.items():
            pools=[own[dna[k][i:i+n]] for i in range(len(dna[k])+1-n)]
            for window,sub in [('all',pools),('first1000',pools[:1000]),('last1000',pools[-1000:])]:
                result.append([n,label,k,window,len(sub),sum(len(s)==1 for s in sub),
                    sum(all(role.get(t)==label for t in s)for s in sub),
                    sum(aa in s and bb in s for s in sub),
                    sum(aa in s and any(t in s for t in jj)for s in sub)])
    save('GB_local.tsv','length model id window starts only_transcript only_group shared_AB shared_AJ',result)
    results=[]
    for g,ctrl,ko,region in [('hip_S','S_Ctrl_','S_KO_','81'),('hip_N','N_Ctrl_','N_KO_','81'),('hip_global','WT_','KO_','81'),('ctx_S','CRTX_S_Ctrl_','CRTX_S_KO_','82')]:
        for unit in ('TPM','effective'):
            d={r['label']:r for r in rows('GB_inputs.tsv')if r['source'].endswith(region)and r['unit']==unit}
            for donor in ('J229','B844'):
                for denominator in ('J229','B844'):
                    def avg(prefix,p):
                        def ratio(r):
                            u,v,w=[float(r[t])for t in ('A960',donor,denominator)]
                            return (u+p*v)/(w-(p*v if donor==denominator else 0))
                        return gm(ratio(r) for k,r in d.items()if k.startswith(prefix))
                    target=avg(ctrl,0)
                    lo,hi=0,.999
                    assert avg(ko,lo)<target<avg(ko,hi)
                    for i in range(60):
                        m=(lo+hi)/2
                        if avg(ko,m)<target:lo=m
                        else:hi=m
                    results.append([g,unit,donor,denominator,avg(ko,0)/target,100*hi,avg(ko,hi)/target])
    save('GB_threshold.tsv','group unit donor A_over fold transfer_percent resulting',results)
if __name__=='__main__':main(Path(sys.argv[1]))
