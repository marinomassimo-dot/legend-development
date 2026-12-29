"""ATP1A3 and ATP1B1 as an alternative to an astrocyte-only account in GSE158684."""
from nuclei import *
targets=['Atp1a3','Atp1b1','Atp1a1','Atp1a2','Atp1b2','Ckb']
assert not set(targets)&set((f.e.tags['ex']+' '+f.e.tags['inh']).split())
arms=f.st.prepare(F)
rows=[]
for cell in ['ex','inh','MGE','PV']:
    for policy in ['basic','full','wide']:
        gated=[f.gate(*a,cell,policy) for a in arms]
        size=[int(g.sum()) for g,x in gated]
        if min(size)<2:continue
        y=np.repeat([0,1],size)
        def vals(key):
            return np.concatenate([((d-m['Ttr']) if key=='depth' else m[key])[g] for (d,m,h),(g,x) in zip(arms,gated)])
        w,smd=f.overlap(np.concatenate([x[g] for g,x in gated]),y)
        raw=np.array([y==k for k in (0,1)]) / np.array(size)[:,None]
        for tag,weight in [('raw',raw),('overlap',w)]:
            if tag=='raw' and policy=='basic':continue
            for key,ref in [(g,'depth') for g in targets]+[('Atp1a3','Atp1b1'),('Atp1a3','Atp1a1'),('Atp1a2','Atp1b2')]:
                a,b=vals(key),vals(ref)
                tot=[int(a[y==k].sum()) for k in (0,1)]
                hits=[int((a[y==k]>0).sum()) for k in (0,1)]
                with np.errstate(divide='ignore',invalid='ignore'):
                    rate=(weight@a)/(weight@b)
                    fold=rate[1]/rate[0]
                    concentration=np.max(weight*a,axis=1)/(weight@a)
                rows.append([cell,policy,tag,key,ref,*size,*np.round(1/(weight**2).sum(axis=1),1),round(smd,4) if tag!='raw' else 'NA',*tot,*hits,
                             *[round(v,5) if np.isfinite(v) else 'NA' for v in [*concentration,fold]]])
with (P/'neuronal.tsv').open('w') as stream:
    writer=csv.writer(stream,delimiter='\t',lineterminator='\n')
    writer.writerow('class gate balance gene denominator nC nL effC effL maxdiff umisC umisL posC posL maxShareC maxShareL fold'.split())
    writer.writerows(rows)
