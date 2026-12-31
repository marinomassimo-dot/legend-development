"""Public Allen mouse subset as in N33 and 381. Align the recorded recipient to the driver soma.
Usage SYN OUT. Three probe gaps, same set, clean pre criteria. No trace export."""
from response381 import *
from voltage import readfile
from contrast import valid
import json
GAPS=(125,250,500)
AT=['onset','eighth','probe']
BANDS=[(-22,-18),(2,6),(6,10),(10,14)]
def events(folder):
    rows=list(csv.DictReader((folder/'draw.tsv').open(),delimiter='\t'))
    for i in range(1,101):
        ep=rows[i]['ext_id']
        audit=folder/(ep+'.json')
        if not audit.exists() or 'audit'not in json.loads(audit.read_text()):continue
        path=folder/(ep+'.npz')
        with np.load(path)as file:
            if not len(file['meta']):continue
            raw={k:file[k]for k in ('meta','cs','ns','p')}
        spikes=np.split(raw['cs'],np.cumsum(raw['ns'])[:-1])
        for (v,x,y),m,p,cs in zip(readfile(path,i),raw['meta'],raw['p'],spikes,strict=True):
            if v['gap']not in GAPS or not valid(v,'main','relative'):continue
            assert np.allclose(m[:2],[v['sweep'],v['driver']])
            assert len(cs)==9 and np.all((0<=cs-p)&(cs-p<8))
            assert abs(p[7]-140)<1
            timing=cs-p
            v.update(timing=timing,rate_raw=float(m[3]))
            def segment(w,origin,delay,start,end):
                left=round((100+origin+delay)*5)+start*5
                t=w[left:left+5*(end-start)]
                return float(np.mean(t,dtype=float))if len(t)==(end-start)*5 else np.nan
            def values(j,w,origin):
                # For the eighth pulse the same pre-train reference is retained for both clocks.
                ref=segment(w,0,0,-15,-2)
                return [[ref-segment(w,origin,d,a,b) for a,b in BANDS]for d in [0,timing[j]]]
            v['voltage']=np.asarray([values(0,x,0),values(7,x,p[7]),values(8,y,0)])
            yield v
def measures(folder,rule):
    bins=collections.defaultdict(list);counts=np.zeros(4,int)
    for i,s,a,b in match(events(folder),'main','relative'):
        ids=tuple(sorted(t['driver']for t in b)) if rule=='fixed'else ()
        counts[0]+=1
        if not all(np.isfinite(v['voltage']).all()for v in [a]+b):counts[1]+=1;continue
        v=a['voltage'];c=np.mean([t['voltage']for t in b],0)
        bins[i,ids,int(a['gap'])].append((s,a['timing'],np.stack([v,c,v-c]),a['first'],a['relative'],a['driver']))
    allsets={}
    for i,k,gap in bins:
        if gap!=125:continue
        z=[bins.get((i,k,g),[])for g in GAPS]
        if min(map(len,z))>=4:allsets[i,k]=z
    print(rule,'total and clipped',*counts[:2],len(allsets),'sets',flush=True)
    return allsets
def dump(out,file,header,rows):
    with open(out/file,'w')as f:
        wr=csv.writer(f,delimiter='\t',lineterminator='\n');wr.writerow(header.split())
        for row in rows:
            assert len(row)==len(header.split())
            wr.writerow([round(float(x),7)if isinstance(x,(float,np.floating))else x for x in row])
def main(folder,out):
    log=[];cover=[];change=[]
    for rule in ('all','fixed'):
        sets=measures(folder,rule)
        ids=[i for i,k in sets]
        print('distinct labels',len(set(ids)),flush=True)
        assert len(set(ids))==len(ids)
        groups=[[[x for x in z[j]] for z in sets.values()]for j in range(3)]
        n=len(ids)
        draw=np.random.default_rng(383009).integers(n,size=(20000,n))
        def stats(r):
            return [r.mean(),np.median(r),*np.quantile(r[draw].mean(1),[.025,.975]),sum(r>0)]
        raw=[]
        for g,group in zip(GAPS,groups):
            times=[np.stack([sw[1]for sw in trials])for trials in group]
            delays=np.stack([a.mean(0) for a in times])
            spread=np.stack([a.std(0,ddof=1) for a in times])
            cover.append([rule,g,len(times),sum(map(len,times)),np.max(np.vstack(times)),*delays.mean(0)[[0,7,8]],*spread.mean(0)[[0,7,8]],*stats(delays[:,7]-delays[:,0]),*stats(delays[:,8]-delays[:,0])])
            z=np.stack([np.mean([sw[2]for sw in trials],0)for trials in group])
            raw.append(z)
            for a,tag in enumerate(['driver','other','difference']):
                for h,idx in enumerate(AT):
                    for j,(lo,hi)in enumerate(BANDS):
                        v=z[:,a,h,:,j]
                        log.append([rule,g,tag,idx,lo,hi,*v.mean(0),*stats(v[:,1]-v[:,0])])
        for l,h in [(0,1),(0,2),(1,2)]:
            for a,tag in enumerate(['driver','other','difference']):
                for j,(lo,hi)in enumerate(BANDS):
                    v=(raw[h]-raw[l])[:,a,2,:,j]
                    for c,mode in enumerate(('command','crossing','increment')):
                        b=v[:,c]if c<2 else v[:,1]-v[:,0]
                        change.append([rule,GAPS[l],GAPS[h],tag,lo,hi,mode,*stats(b)])
    dump(out,'anchor383.tsv','rule gap experiments n max_ms first_ms eighth_ms probe_ms sd1 sd8 sd9 change8 median8 lo8 hi8 positive8 change9 median9 lo9 hi9 positive9',cover)
    dump(out,'voltage383.tsv','rule gap comparison pulse lo_ms hi_ms command crossing shift median lo hi positive',log)
    dump(out,'gap383.tsv','rule from to comparison lo_ms hi_ms anchor change median lo hi positive',change)
if __name__=='__main__':main(*map(Path,sys.argv[1:]))
