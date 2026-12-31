"""Diagnostic joins, shared joins and denominator changes in organoid RNA."""
from ordinals import save
from choices import rows
import math,statistics as st
aliases='C1 C2 K1 K2 K3 K4'.split()
def ratios(x,y):
    return [a/b if b else 0 for a,b in zip(x,y)]
def summary(v):
    if min(v)<=0:return ['NA']*6
    def gm(t):return st.geometric_mean(t)
    def div(k):return gm([x for i,x in enumerate(v) if i>=2 and i!=k])/gm([x for i,x in enumerate(v) if i<2 and i!=k])
    omit=[div(i)for i in range(6)]
    return [gm(v[:2]),gm(v[2:]),div(-1),min(omit),max(omit),sum(x>y for x in v[2:] for y in v[:2])]
def group(d,names):
    return [st.geometric_mean(t) for t in zip(*(d[x]for x in names))]
def values(q):
    return {a['site']:[int(a[i])for i in aliases] for a in rows('iso_sites.tsv') if a['quality']==q}
def refs(d):
    return {'total_M':[int(r['reads'])/1e6 for r in rows('iso_libraries.tsv')],
            'preSYP':group(d,'SYN1 SYT1 SYP'.split()),'preSNAP':group(d,'SYN1 SYT1 SNAP25'.split()),
            'GABBR1':d['GABBR1'],'GABBR2':d['GABBR2']}
def shared():
    sites={}
    for l in rows('GB_paths.tsv'):
        if l['ref']!='GRCh38.113':continue
        seq=[tuple(map(int,t.split('-')))for t in l['coding_path'].split(',')]
        assert l['strand']=='-'
        sites[l['transcript']]=(int(l['cds_nt'])//3,{(b[1],a[0]) for a,b in zip(seq,seq[1:])})
    a=set.intersection(*(s for k,s in sites.values()if k==961))
    b=set.intersection(*(s for k,s in sites.values()if k==844))
    assert b<=a
    return a,b,sites
def main():
    a,b,p=shared()
    check=[];site=[];pan=[];main=[]
    for q in ['exact','Q20']:
        d=values(q)
        gb1={tuple(map(int,s.split(':')[2:4])):s for s in d if s.startswith('GABBR1:')}
        assert b<=gb1.keys()
        if q=='exact':
            for j,s in sorted(gb1.items()):
                check.append([s,int(j in a),int(j in b),','.join(f'{t}({k})'for t,(k,y)in p.items() if j in y) or 'NA'])
        v=refs(d)
        shared_sites=sorted(b)
        for label,ss in [('shared',shared_sites),('common3',shared_sites[:5]),('common5',shared_sites[-5:])]:
            v[label]=group(d,[gb1[j] for j in ss])
        h={'skip':gb1[29629107,29631396],'A3':gb1[29629107,29630458],'A5':gb1[29630643,29631396],'mix':gb1[29627646,29629087]}
        x={k:d[s]for k,s in h.items()}
        x.update({'meanA':group(x,['A3','A5']),'common5':v['common5'],'common3':v['common3']})
        for l in rows('iso_eligibility.tsv'):
            if l['union_permitted']=='1':x[l['gene']]=d[l['gene']]
        for t,vec in x.items():
            for n,z in v.items():main.append([q,t,n,*summary(ratios(vec,z))])
        for g in ['GABBR1','GABBR2']:
            for s,z in d.items():
                if s.startswith(g+':'):
                    for n in ('total_M','shared'):
                        site.append([q,g,s,n,*summary(ratios(z,v[n]))])
        for g in x:
            useful=[s for s,z in d.items()if s.startswith(g+':') and min(z)>0]
            if not useful:continue
            for n in ('total_M','shared'):
                rr=[summary(ratios(d[s],v[n]))for s in useful]
                pan.append([q,g,n,len(rr),sum(z[2]>1 for z in rr),sum(z[3]>1 for z in rr),sum(z[4]<1 for z in rr),min(z[2] for z in rr),st.median(z[2] for z in rr),max(z[2] for z in rr)])
    fc=' ref C K fold omit_min omit_max K_higher_of8'
    save('iso_context.tsv','site A961 B844 coding_paths',check)
    save('iso_genes.tsv','quality target'+fc,main)
    save('iso_joins.tsv','quality target site'+fc,site)
    save('iso_pattern.tsv','quality target ref six_positive above_one omit_all_above omit_all_below min median max',pan)
if __name__=='__main__':main()
