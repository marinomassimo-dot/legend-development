"""Only published aggregate reference junctions. No assumed Wwox effect.
python3 junction197.py IG1_CACHE DEVELOPMENT_CACHE VISUAL_CACHE OUTPUT
"""
from general194 import *
def write(out,k,header,rows):
    write_table(out/(k+'197.tsv'),header,[[('NA' if not np.isfinite(t) else round(float(t),7)) if isinstance(t,(float,np.floating)) else t for t in r]for r in rows])
def txpaths(cache):
    ex=defaultdict(list)
    with gzip.open(cache/'gtf.gz','rt')as f:
        for l in f:
            if '\texon\t' not in l or 'gene_name "Slc25a25"' not in l:continue
            t=l.split('transcript_id "')[1].split('"')[0]
            c,_,_,a,b,_,s,*more=l.split('\t',7)
            assert c=='2' and s=='-'
            ex[t].append((int(a),int(b)))
    return {t:[('chr2','-',r+1,a-1) for (a,b),(l,r) in zip(sorted(x,reverse=True),sorted(x,reverse=True)[1:])]for t,x in ex.items()}
def ratio(a,b):return a/b if b else np.nan
def indexpaths(cache):
    alltx=txpaths(cache)
    pairs={int(r['exact'].split('-')[-1]):r['transcript'] for r in read('peptide196.tsv')}
    pairs.update({6:'ENSMUST00000127961',7:'ENSMUST00000136361',8:'ENSMUST00000153886'})
    j={k:alltx[t] for k,t in pairs.items()}
    for a,b in [(2,3),(4,5),(6,7)]:assert j[a][0]==j[b][0]
    assert len(set(q[0]for q in j.values()))==5
    return alltx,pairs,j
def main(cache,d,v,out):
    for path,index in [(cache,'ig1.sha256'),(d,'dev193.sha256'),(v,'visual182.sha256')]:check(path,index)
    alltx,pairs,j=indexpaths(cache)
    k=next(i for i,t in enumerate(genes)if t=='Slc25a25')
    common=set.intersection(*(set(q)for q in j.values()))
    want=set(u for q in alltx.values()for u in q)
    names=['start1','start23','start45','start67','start8','inc5','inc3','skip','shared5','shared3']
    ev=[j[a][0]for a in [1,2,4,6,8]]+[j[3][2],j[3][3],j[2][2],j[2][1],j[2][3]]
    assert common==set(ev[-2:])
    assert len(ev)==len(set(ev))
    name=dict(zip(ev,names))
    info=[];raw=[];summary=[]
    for src,path in [('age',d),('light',v)]:
        lab,a,match=counts(path,want,src=='light')
        lab=np.array(lab)
        for u in sorted(want):
            info.append([src,*u,name.get(u,'-'),','.join(str(h)for h in sorted(j)if u in j[h]) or 'none',','.join(sorted(t for t,x in alltx.items()if u in x and t not in pairs.values())) or 'none',match.get(u,'NA'),sum(a[u])])
        m,arr=static(d,src)
        assert np.array_equal(m,lab)
        x=np.stack([a[u]for u in ev])
        assert np.array_equal(x[5:8],arr[k])
        for r,y in zip(lab,x.T):raw.append([src,*r,*y])
        groups=[(key,'all') for key in (ages if src=='age' else order)]
        if src=='light':groups+=list(product(order,clock))
        for key,sub in groups:
            ix=np.flatnonzero((lab[:,0]==key)&((lab[:,1]==sub)|(sub=='all')))
            xx=x[:,ix]
            ss=xx.sum(1)
            assert len(ix)>0
            c,h,skip=ss[5:8]
            covered=((xx[5]+xx[6]+xx[7])>0).sum()
            direct=ratio((c+h)/2,(c+h)/2+skip)
            loo=[]
            for i in range(len(ix)):
                b=ss-xx[:,i]
                loo.append(ratio(b[5]+b[6],b[5]+b[6]+2*b[7]))
            starts=sum(ss[:5])
            summary.append([src,key,sub,len(ix),covered,c,h,skip,direct,ratio(c,c+skip),ratio(h,h+skip),min(loo),max(loo),
                            sum(ss[-2:]),ratio(c+h,sum(ss[-2:])),ratio(2*skip,sum(ss[-2:])),starts,*ss[:5]])
    write(out,'edges','series chrom strand lower upper use isoforms extra_transcripts record count',info)
    write(out,'raw','series group condition accession '+' '.join(names),raw)
    write(out,'ref','series group sub n observed inc5 inc3 skip fraction frac5 frac3 drop_min drop_max shared_sum inc_norm skip_norm starts '+' '.join(names[:5]),summary)
if __name__=='__main__':main(*map(Path,sys.argv[1:]))
