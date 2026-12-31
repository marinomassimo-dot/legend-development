"""Reconcile marginals then attribute read membership to finite support vs available mismatch."""
from collections import defaultdict,Counter
from pathlib import Path
import sys,hashlib
from ordinals import save
from choices import rows
from isoanchors import summary,ratios
def run(d):
    audit=[];groups={};summ=[];cross=[];support=[];loc=[]
    overall={(r['site'],r['quality']):r for r in rows('link_counts.tsv')}
    for lib in rows('iso_libraries.tsv'):
        alias=lib['alias'];f=d/(lib['run']+'.accepted.counts')
        a=f.read_text().splitlines();assert a[0].split()[1:3]==[lib['reads'],lib['bases']]
        tot=Counter();r=[]
        for l in a[1:]:
            tag,s,n,*more=l.split()
            if tag!='GROUP':continue
            u={}
            for t in s.split(','):
                name,j,flag=t.split(':');j=int(j);flag=int(flag)
                assert 0<=j<=45 and flag in (1,3,4,6)
                u[name]=(j,int(bool(flag&1)),int(bool(flag&2)))
                for k,cond in zip(['exact','Q20','forward_word'],[1,flag&2,flag&1]):
                    if cond:tot[name,k]+=int(n)
            r.append((u,int(n)))
        for k,v in overall.items():assert tot[k]==int(v[alias]),(alias,k,v[alias],tot[k])
        groups[alias]=r
        audit.append([lib['run'],len(r),sum(n for _,n in r),len(overall),hashlib.sha256(f.read_bytes()).hexdigest()])
    for quality in ('exact','Q20'):
        scales=defaultdict(list)
        for lib,records in groups.items():
            pos=defaultdict(Counter)
            for u,n in records:
                for k,(j,o,h) in u.items():
                    if quality=='exact'or h:pos[k][j,o]+=n
            for key in sorted({k for k,q in overall}):
                c=pos[key]
                support.append([quality,lib,key,sum(c.values()),len(c),max(c.values(),default=0)])
                scales[key].append(len(c))
            for left,right in [('spliceAout','spliceA'),('spliceCout','spliceC'),('spliceA','spliceAC'),('spliceC','spliceAC')]:
                for source,target,delta in [(left,right,10),(right,left,-10)]:
                    a=Counter()
                    for u,n in records:
                        if source not in u:continue
                        j,o,h=u[source]
                        if quality=='Q20' and not h:continue
                        a['all']+=n
                        if target in u:
                            assert u[target][:2]==(j+delta,o)
                            k='paired' if quality=='exact' or u[target][2] else 'lowq'
                        elif not 0<=j+delta<=45:k='outside'
                        elif source=='spliceAC'and ('spliceA'in u or 'spliceC'in u):k='alternative'
                        else:k='unmatched'
                        a[k]+=n
                    cross.append([quality,lib,source,target,*[a[k]for k in ('all','paired','outside','alternative','lowq','unmatched')]])
        for k in ['spliceA','spliceAout','spliceAin','spliceC','spliceAC','B','Bcds0','Bcds1','Bcds2']:
            for ref in ('B','common0','common1','common2'):
                summ.append([quality,k,ref,*summary(ratios(scales[k],scales[ref]))])
            loc.append([quality,k,*scales[k]])
    save('local_margins.tsv','run patterns union_reads checks aggregate_sha256',audit)
    save('local_overlap.tsv','quality library observed check n both outside alternate low_quality mismatch',cross)
    save('local_offsets.tsv','quality library site all distinct max_multiplicity',support)
    save('local_distinct.tsv','quality site C1 C2 K1 K2 K3 K4',loc)
    save('local_effect.tsv','quality site ref C K fold omit_min omit_max K_higher_of8',summ)
if __name__=='__main__':run(Path(sys.argv[1]))
