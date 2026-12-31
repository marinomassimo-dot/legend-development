"""Human organoid coverage by position. Report correlated windows separately, no molecule attribution."""
from isoanchors import values,refs,group,summary,ratios
from ordinals import save
from choices import calc
items=[];cov=[]
for quality in ('exact','Q20'):
    d=values(quality);r=refs(d)
    m={k.split(':')[1]:v for k,v in d.items()if k.startswith('ADORA1:')and k.count(':')==1}
    for key in ('common','tail'):
        m[key+'12']=group(m,[key+str(j)for j in (1,2)])
    m['common123']=group(m,['common1','common2','common3'])
    for key,n in [('shortJoin',203165056),('longJoin',203165261)]:
        m[key]=d[f'ADORA1:1:203129182:{n}:+:1:1']
    base={k:m[k]for k in ('common123','shared','short','longJoin','shortJoin')}
    for k,t in m.items():
        cov.append([quality,k,*t])
        for h,v in (r|base).items():
            items.append([quality,k,h,*summary(ratios(t,v))])
save('ado_counts.tsv','quality region C1 C2 K1 K2 K3 K4',cov)
save('ado_effect.tsv','quality region ref C K fold omit_min omit_max K_higher_of8',items)
