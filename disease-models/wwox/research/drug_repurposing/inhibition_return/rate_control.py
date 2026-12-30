"""Post hoc denominator and availability challenge for matched induction rates."""
from transfer import read,connect,write,np,sys,defaultdict


def control(path,db):
    x,i,g,complete,direct,stable=read(path)
    c=None if db=="--cached-only" else connect(db)
    select=(i[:,7]=='coarse')&(i[:,10]=='250')
    p=i[:,0];rate=i[:,14].astype(int)
    wait=np.full(len(p),np.nan);order=wait.copy()
    for u in (np.flatnonzero(select) if c is not None else []):
        if np.isfinite(x[u,0,3]):
            wait[u]=c.execute('SELECT previous_pulse_dt FROM stim_pulse WHERE id=?',(int(x[u,0,3]),)).fetchone()[0]
        order[u]=c.execute('SELECT julianday(start_time)*86400 FROM recording WHERE id=?',(int(i[u,9]),)).fetchone()[0]
    out=[]
    for lo,hi in [(20,50),(50,100)]:
        common=select&stable
        for mode in ('stable','two','observed','wash','nearest','all_initials','all_returns'):
            blocks=defaultdict(list)
            for pid in np.unique(p[common]):
                q=(p==pid)&select
                both=[q&(rate==u) for u in [lo,hi]]
                if min((b&stable).sum() for b in both)<3:continue
                bothok=(x[:,[0,8],1]==1).all(1)&np.isfinite(x[:,[0,8],0]).all(1)
                if mode=='stable':k=stable
                if mode=='two':k=bothok&(x[:,[0,8],12]==1).all(1)
                if mode=='observed':k=bothok
                if mode=='all_initials':k=(x[:,0,1]==1)&np.isfinite(x[:,0,0])
                if mode=='all_returns':k=(x[:,8,1]==1)&np.isfinite(x[:,8,0])
                if mode=='wash':k=stable&np.isfinite(wait)&(wait>=10)
                if mode=='nearest':k=stable&np.isfinite(order)
                sets=[np.flatnonzero(b&k) for b in both]
                if mode=='nearest':
                    options=sorted((abs(order[a]-order[b]),a,b) for a in sets[0] for b in sets[1])
                    ids=[[],[]]
                    for sec,a,b in options:
                        if sec>90:break
                        if a not in ids[0] and b not in ids[1]:
                            ids[0].append(a);ids[1].append(b)
                    sets=[np.array(s,dtype=int) for s in ids]
                if min(map(len,sets))<3:continue
                blocks[i[sets[0][0],3]].append((sets,both))
            for y,vals in [('postsyn_mV',g['response']),('rawfit_mV',g['fit']),('baselinefit_mV',g['noise']),
                           ('prior_interval_s',np.tile(wait[:,None],(1,12))),('voltage_mV',g['base']),
                           ('resistance_MOhm',g['rin']),('slope_V_s',g['slope']),('peak_mV',g['peak']),
                           ('latency_ms',g['latency'])]:
                if c is None and (mode in ('wash','nearest') or y=='prior_interval_s'):continue
                if mode.startswith('all_') and y!='postsyn_mV':continue
                cols=[0,8]
                if mode=='all_initials':cols=[0]
                if mode=='all_returns':cols=[8]
                data=[];counts=np.zeros(4,int);pairs=0
                for entries in blocks.values():
                    cell=[]
                    for sets,both in entries:
                        a=np.array([vals[idx][:,cols].mean(0) for idx in sets])
                        if not np.isfinite(a).all():continue
                        cell.append(a);pairs+=1
                        counts+=np.array([*map(len,sets),*[b.sum() for b in both]])
                    if cell:data.append(np.mean(cell,0))
                if not data:continue
                data=np.array(data)
                groups=[('start' if col==0 else 'return1',data[:,:,j]) for j,col in enumerate(cols)]
                if len(cols)==2 and y not in ['prior_interval_s','voltage_mV','resistance_MOhm']:
                    groups.append(('difference',data[:,:,1]-data[:,:,0]))
                for position,a in groups:
                    diff=a[:,1]-a[:,0]
                    leave=(diff.sum()-diff)/(len(diff)-1) if len(diff)>1 else [float('nan')]
                    out.append([lo,hi,mode,y,position,len(diff),pairs,*counts,*map(float,[a[:,0].mean(),a[:,1].mean(),diff.mean(),np.median(diff)]),
                                int(sum(diff>0)),float(min(leave)),float(max(leave))])
    write('rate_control' if c is not None else 'rate_subset','low high filter metric position prefixes pairs n_low n_high observed_low observed_high low_avg high_avg change median positive omit_min omit_max',out)


if __name__=='__main__':control(*sys.argv[1:])
