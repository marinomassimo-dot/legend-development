"""Hippocampal extension of junction258. Retain class summaries only.
Records are corrected paths. Their last coordinate does not identify a bona fide cleavage site.
"""
from pathlib import Path
from collections import defaultdict,Counter
import sys,math,gzip,tarfile,csv,statistics,re
import junction258 as j
def endpoints(p):
    z=p[8].split(b';%;')
    coords=[]
    for b in z:
        if b.startswith(b'chr5_')and b.endswith(b'_+'):
            _,a,end,_=b.split(b'_');coords.append((int(a),int(end)))
    if not coords:return 'unknown'
    end=max(v for _,v in coords)
    if end<89234797:return 'upstream'
    if end<89235507:return 'prior_to_final_shared_exon'
    if abs(end-89235794)<=150:return 'near_C_end'
    if end<89235794-150:return 'before_C_window'
    if abs(end-89239653)<=150:return 'near_B_end'
    return 'distal_other'
def group(p):
    a,m,r,major,mid,sub=p[2].decode().split('::')
    return (a,m,r,mid,sub)
def observe(f,labels):
    for line in f:
        if b'ENSMUSG00000060961.' in line:
            p=line.rstrip().split(b'\t')
            if p[1].startswith(b'ENSMUSG00000060961.'):
                tag,flank=j.classify(p)
                labels[group(p)][p[3]][p[4]].add((tag,flank,endpoints(p)))
        yield line
def summaries(labels):
    extra=[];details=[]
    for k,data in sorted(labels.items()):
        cell=[];ep=defaultdict(Counter)
        for molecules in data.values():
            record=Counter()
            for calls in molecules.values():
                fc={e for u,f,e in calls}
                end=next(iter(fc))if len(fc)==1 else 'ambiguous'
                forms={u for u,f,e in calls}
                if 'skip'in forms and forms.intersection({'include','partial'}):t='conflict'
                else:t=next(s for s in ('skip','include','partial','neither')if s in forms)
                ep[end][t]+=1;record[t]+=1
                if any(f for u,f,e in calls if u==t):
                    ep[end]['flanked_'+t]+=1;record['flanked_'+t]+=1
            cell.append(record)
        for e,v in sorted(ep.items()):
            extra.append([*k,e,*[v[t]for t in ('skip','include','partial','neither','conflict','flanked_skip','flanked_include')]])
        for key in ('','flanked_'):
            z=[(r[key+'skip'],r[key+'include'])for r in cell if r[key+'skip']+r[key+'include']>0]
            vals=[s/(s+i)for s,i in z]
            s=sum(s for s,i in z);i=sum(i for s,i in z)
            odds=[(s-a)/(s+i-a-b)for a,b in z if s+i>a+b]
            loo=[(sum(vals)-f)/(len(vals)-1)for f in vals] if len(vals)>1 else []
            def sn(a):return round(a,7)if isinstance(a,float)and math.isfinite(a)else a
            def mx(v,fn):return sn(fn(v))if v else 'NA'
            details.append([*k,key[:-1]or 'complete',len(cell),len(z),sum(1 for a,b in z if a and b),s,i,mx(vals,statistics.mean),mx(loo,min),mx(loo,max),mx(odds,min),mx(odds,max),mx([(a+b)/(s+i)for a,b in z],max)])
    return details,extra
def run(o,arg):
    file=Path(arg) if arg.endswith('.tar') else None
    name=Path(arg).name.split('_AllInfo')[0]
    assert re.fullmatch('P(14|21)_SC_M[1-9]_HIPP',name)
    stream=j.Buffered(j.blocks(name,file))
    labels=defaultdict(lambda:defaultdict(lambda:defaultdict(set)))
    with tarfile.open(fileobj=stream,mode='r|',bufsize=262144)as tar:
        f=next(iter(tar));assert f.isfile() and f.name.endswith(name+'_AllInfo.tsv.gz')
        with gzip.open(tar.extractfile(f),'rb')as x:n,h,s=j.aggregate(observe(x,labels),name)
        assert tar.next() is None
    while stream.read(1024**2):pass
    details,extra=summaries(labels)
    def write(suffix,h,rows):
        with open(o/(name+'.'+suffix+'.tsv'),'w')as f:
            w=csv.writer(f,delimiter='\t',lineterminator='\n');w.writerow(h);w.writerows(rows)
    write('summary',h,s)
    write('cells',h[:5]+'event total_cells informative_cells mixed_cells skip include equal_cell_mean equal_omit_min equal_omit_max unit_omit_min unit_omit_max largest_share'.split(),details)
    write('ends',h[:5]+'last_base skip include partial neither conflict flanked_skip flanked_include'.split(),extra)
    print(name,stream.hash.hexdigest(),stream.n,n,len(s),flush=True)
if __name__=='__main__':
    for arg in sys.argv[2:]:run(Path(sys.argv[1]),arg)

