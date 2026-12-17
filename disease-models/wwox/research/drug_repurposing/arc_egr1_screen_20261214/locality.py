"""Post-selection locality diagnostic on expressed genes outside the RNA screen."""
import sys
import numpy as np
from pathlib import Path
import screen

def run(folder, out):
    out.mkdir(exist_ok=True, parents=True)
    ids, names, gsms, vehicle, markers, y, ratio, _ = screen.load(folder)
    module = {g:k for k, members in screen.PANELS.items() for g in members.split()}
    gene_rows=[]
    for idx, name in enumerate(names):
        if idx in vehicle:
            continue
        e = y[:,idx]-np.median(y[:,vehicle],axis=1)
        for g,d in zip(markers,e):
            gene_rows.append(dict(compound=name,gsm=gsms[idx],marker=g,module=module.get(g,'anchor'),delta=d))
    screen.write(out,'gene_check',gene_rows)

    # Compare coherent panel movement to common vehicle shifts and individual-gene movement.
    resp=[markers.index(g) for g in screen.PANELS['respiration'].split()]
    syn=[markers.index(g) for g in screen.PANELS['synapse'].split()]
    other=[markers.index(g) for g in screen.PANELS['other_IEG'].split()]
    rows=[]
    for i,name in enumerate(names):
        ref=[j for j in vehicle if j!=i]
        block=[j for j in ref if ids[j].split('.')[1]==ids[i].split('.')[1]]
        views={'CPM':(y,ref),'ratio':(ratio,ref)}
        if block:
            views['ID_block']=(y,block)
        for k,(m,v) in views.items():
            vals=m[:,i]-np.median(m[:,v],axis=1)
            rows.append(dict(compound=name,gsm=gsms[i],control=int(i in vehicle),reference=k,
                             respiration_mean=vals[resp].mean(),respiration_down=int((vals[resp]<0).sum()),
                             synapse_mean=vals[syn].mean(),synapse_up=int((vals[syn]>0).sum()),
                             other_IEG_up=int((vals[other]>0).sum()),NPAS4=vals[markers.index('NPAS4')],
                             FOS=vals[markers.index('FOS')]))
    screen.write(out,'coherence',rows)
    for case in [0,1]:
        for k in ['CPM','ratio']:
            sub=[r for r in rows if r['control']==case and r['reference']==k]
            print('control?',case,k,len(sub),'11 down',sum(r['respiration_down']==11 for r in sub),
                '12 up',sum(r['synapse_up']==12 for r in sub),'both',sum(r['respiration_down']==11 and r['synapse_up']==12 for r in sub))

    it=screen.data(folder/'GSE110256_combined.count.txt.gz',screen.COUNTS)
    assert next(it)[8:]==ids
    genes,raw=[],[]
    for r in it:
        genes.append(r[3].upper())
        raw.append(np.array(r[8:],float))
    raw=np.stack(raw)
    indices=np.array(sorted([i for i in range(len(names)) if i not in vehicle],key=lambda i:gsms[i]))
    focus=np.where([2983350<=int(gsms[i][3:])<=2983355 for i in indices])[0]
    assert len(focus)==6 and np.all(np.diff(focus)==1)
    exclude=set(markers)|{'AGT','ACE','ACE2','AGTR1A','AGTR1B','AGTR2','REN1','BDKRB2'}
    cpm=(raw*1e6/raw.sum(axis=0))[:,indices]
    kept=(np.median(cpm,axis=1)>=5)&np.array([g not in exclude and not g.startswith('CES1') for g in genes])
    x=np.log2(1+cpm[kept])
    x-=np.median(x,axis=1,keepdims=True)
    print('Excluded all anchors and panel genes. Off-panel rows:',len(x))
    x/=np.linalg.norm(x,axis=0)
    similarity=x.T@x
    np.fill_diagonal(similarity,-np.inf)
    windows=[]
    for start in range(len(indices)-5):
        idx=np.arange(start,start+6)
        within=similarity[np.ix_(idx,idx)]
        value=within[np.triu_indices(6,k=1)]
        neighbors=np.argmax(similarity[idx],axis=1)
        windows.append(dict(first=gsms[indices[start]],last=gsms[indices[start+5]],mean_cosine=np.mean(value),
                            median_cosine=np.median(value),internal_nearest=int(np.isin(neighbors,idx).sum())))
    screen.write(out,'windows',windows)
    target=windows[focus[0]]
    print(target)
    print('windows at least as high', {k:sum(r[k]>=target[k] for r in windows) for k in ('mean_cosine','median_cosine','internal_nearest')},len(windows))
    rows=[]
    for j in focus:
        i=indices[j]
        nearby=indices[focus[focus!=j]]
        match=indices[np.argmax(similarity[j])]
        values=screen.summarize(markers,y[:,i],y[:,nearby])
        rows.append(dict(compound=names[i],gsm=gsms[i],library=ids[i],nearest=names[match],cosine=max(similarity[j]),**values))
    screen.write(out,'neighbours',rows)

    # Post hoc contrasts against the closest 3, 5 and 10 active profiles. No new hits are selected.
    rows=[]
    for j,i in enumerate(indices):
        order=np.argsort(-similarity[j])
        for n in (3,5,10):
            nearest=indices[order[:n]]
            values=screen.summarize(markers,y[:,i],y[:,nearest])
            margin=min(values[g] for g in ('ARC','EGR1'))-values['other_IEG']
            rows.append(dict(compound=names[i],gsm=gsms[i],n=n,comparators=','.join(gsms[t] for t in nearest),
                             mean_cosine=similarity[j,order[:n]].mean(), **values,excess=margin,
                             selective_floor=int(screen.stages(values)[3] and screen.checks(values)['selectivity'])))
    screen.write(out,'closest_actives',rows)
    focus_names = {names[i] for i in indices if screen.stages(
        screen.summarize(markers,y[:,i],y[:,vehicle]))[3]}
    screen.write(out,'followup',[r for r in rows if r['compound'] in focus_names])


if __name__ == '__main__':
    run(Path(sys.argv[1]), Path(sys.argv[2]))
