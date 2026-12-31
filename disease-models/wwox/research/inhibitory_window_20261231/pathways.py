"""Public mouse only. Negative input on receiver vs positive input on recorded driver."""
from decay import select,connect,Path,defaultdict,save,stats,np,sys,dataset,match,history
from choose import SOURCE,FIELDS,group
from trace import sources
def run(folder,out):
    sel=select(folder)
    db=connect(folder)
    fields=FIELDS+',da.device_id as preid,db.device_id as postid'
    src=SOURCE.replace(' where',' join electrode da on da.id=a.electrode_id join electrode db on db.id=b.electrode_id where')
    ep=defaultdict(set)
    for r in db.execute('select '+fields+src):
        if group(r)!='E_pvalb':continue
        for kind in ['annotated','qc']:
            if kind=='annotated'or r['qc_pass']:
                ep[kind,r['experiment_id'],r['postid']].add(r['preid'])
    rows=dataset(folder,1,100)
    history(rows,folder,1,100)
    report=[];co=[];effects=[]
    for rule in ['annotated','qc']:
        controls={};opp=[]
        for i,v in enumerate(sel[1:],1):
            q=ep[rule,v['experiment_id'],v['preid']]
            c=set(sources(db,v))-{v['preid']}
            h=q&c
            controls[i]=h
            opp.append([bool(q),v['postid']in q,bool(q-{v['postid']}),bool(h),len(h)])
        report.append([rule,len(opp),*np.sum(opp,axis=0)])
        for r in ['main','stable']:
            pairs=[];times=[];anyc=defaultdict(list);common=defaultdict(list);remaining=defaultdict(list)
            for i,s,a,b in match(rows,r,'relative'):
                u=[x for x in b if x['driver']in controls[i]]
                t=[x for x in b if x['driver']not in controls[i]]
                pairs.append([i,s,len(u),len(t)])
                keys=['first','last','late','relative']
                compare=lambda h:[a[k]-np.mean([w[k]for w in h])for k in keys]
                anyc[i].append(compare(b))
                if t:
                    common[i].append(compare(b))
                    remaining[i].append(compare(t))
                if 'onset'not in a:continue
                for x in u:
                    elapsed=1000*(a['onset']-x['onset'])-200-x['gap_ms']
                    times.append((i,s,elapsed))
            for z,label in [(anyc,'all'),(common,'common'),(remaining,'exclude')]:
                for j,k in enumerate(keys):
                    effects.append([rule,r,label,k,len(z),sum(map(len,z.values())),*stats([np.mean(g,0)[j]for g in z.values()])])
            for label,p in [('any',pairs),('also_drives_pv',[v for v in pairs if v[2]]),('alternative_control',[v for v in pairs if v[2]and v[3]]),('with_time',times),('preceding',[v for v in times if v[2]>=0]),('preceding_100',[v for v in times if 0<=v[2]<=100]),('preceding_500',[v for v in times if 0<=v[2]<=500]),('preceding_1000',[v for v in times if 0<=v[2]<=1000])]:
                co.append([rule,r,label,len(set(v[0]for v in p)),len(set(tuple(v[:2])for v in p)),len(p)])
    db.close()
    save(out/'pathways.tsv','incoming experiments any reciprocal third third_control drivers',report)
    save(out/'path_flow.tsv','incoming filter rule experiments sweeps rows',co)
    save(out/'path_effect.tsv','incoming filter selection endpoint experiments sweeps positive q25 median q75 mean omit_low omit_high',effects)
if __name__=='__main__':run(Path(sys.argv[1]),Path(sys.argv[2]))
