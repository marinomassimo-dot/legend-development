"""Public GSE158684. From root with pinned inputs, run lineage321.py OUT."""
from receptor308 import load,ratio,dump,baseline,coverage,HERE,csv,sys,np,Path
from loop4_checks import selection

L='DLX1 DLX2 DLX5 DLX6 ARX LHX6 ERBB4'.split()
G='NPTN GPHN SLC12A5 GABRA1 GABRA2 GABRG2 GAD1 GAD2 SLC32A1 PVALB SYT2 SST NPY SLC6A1 KCNC1 KCNC2'.split()
P=[('GAD2','GAD1'),('SLC32A1','GAD1'),('SLC32A1','GAD2'),('SYT2','GAD1'),('GABRA1','GABRG2')]
def run(out):
    names,z,d,k,m,unique,st=load(G+L)
    assert names[:len(G+L)]==G+L
    u=z[:,:len(G)].astype(float);ind=z[:,len(G):len(G+L)]>0
    with open(HERE/'matched305.tsv')as f:
        ref={(int(t['threshold']),int(t['bins']),t['gene']):t for t in csv.DictReader(f,delimiter='\t') if t['group']=='inh' and t['gene']in G[:6]}
    other=sum(x.sum(1)>=2 for key,x in m.items() if key!='inh')
    rows=[];rat=[];seen=[];swaps=[]
    for group in ('original','lineage','without_LHX6_ERBB4','without_DLX5_DLX6'):
        h={'original':m['inh'],'lineage':ind,'without_LHX6_ERBB4':ind[:,:5],'without_DLX5_DLX6':ind[:,[0,1,4,5,6]]}[group]
        for thr in [2,3]:
            for bins in (3,5,10):
                for match in (['exact'] if group=='original'else ['depth','subtype']):
                    for floor in (500,1000):
                        use=(h.sum(1)>=thr)&(other==0)&(d>=floor)
                        if not use.any():continue
                        if group=='original':assert np.array_equal(use,unique&(m['inh'].sum(1)>=thr)&(d>=floor))
                        b=np.searchsorted(np.quantile(d[use],np.arange(1,bins)/bins),d,side='right')
                        if match=='exact':b=b*8+h@(2**np.arange(3))
                        if match=='subtype':b=b*4+ind[:,5]*2+ind[:,6]
                        count=[np.bincount(b[use&arm],minlength=b.max()+1)for arm in (~k,k)]
                        mass=np.minimum(*count)
                        if mass.sum()==0:continue
                        prof=[];ids=[]
                        for arm,n in zip([~k,k],count):
                            before=use&arm;ok=before&(mass[b]>0)
                            weights=mass[b[ok]]/n[b[ok]]/mass.sum()
                            ids.append([np.where(before)[0],np.where(ok)[0]])
                            assert np.isclose(weights.sum(),1)
                            prof.append([u[ok].sum(0),(u[ok]>0).sum(0),np.mean(u[before]/d[before,None],axis=0)*1e6,
                                         np.mean(u[ok]/d[ok,None],axis=0)*1e6,(weights/d[ok])@u[ok]*1e6,
                                         weights@u[ok]*1e6/(weights@d[ok])])
                        key=[group,thr,bins,match,floor,mass.sum(),*[len(x)for arm in ids for x in arm]]
                        a,l=prof
                        for j,g in enumerate(G):
                            vals=[ratio(l[f][j],a[f][j]) for f in (2,3,4,5)]
                            rows.append(key+[g,int(a[0][j]),int(l[0][j]),int(a[1][j]),int(l[1][j]),a[4][j],l[4][j],*vals])
                            if group=='original'and floor==500 and j<6:
                                t=(thr,bins,g);r=ref[t]
                                for label,value in zip(('ctrl_UMI','loss_UMI','ctrl_CPM','loss_CPM'),(a[0][j],l[0][j],a[4][j],l[4][j])):
                                    baseline(label,value,float(r[label]),axes=[('weight',mass.sum())],reference_axes=[('weight',int(r['support']))],settings=t,reference_settings=t,atol=1.1e-6)
                                seen.append(t)
                        for g,r in P:
                            vals=[]
                            for i,(before,kept) in enumerate(ids):
                                v=[ratio(prof[i][f][G.index(g)],prof[i][f][G.index(r)]) for f in (2,3,4,5)]
                                if np.isfinite(v).all():
                                    delta=selection(before,kept,kept,before=v[0],restricted=v[1],after=v[2])
                                    assert np.isclose(delta['attrition']+delta['adjustment'],v[2]-v[0])
                                vals.append(v)
                            rat.append(key+[g,r,vals[0][2],vals[1][2],*[ratio(y,x)for x,y in zip(*vals)]])
    assert coverage('matched305 inhibitory',ref,seen,required=['ctrl_UMI','loss_UMI','ctrl_CPM','loss_CPM'],available=next(iter(ref.values())))['status']=='complete'
    for loss,mask in zip(('control','loss'),(~k,k)):
        base=mask&(d>=500)&(other==0)
        for t in (2,3):
            a=base&(m['inh'].sum(1)>=t);b=base&(ind.sum(1)>=t)
            swaps.append([loss,t,a.sum(),b.sum(),(a&b).sum(),(a&~b).sum(),(b&~a).sum()])
    k0='group threshold bins match depth weight ctrl_all ctrl_kept loss_all loss_kept '
    dump(out/'gate321.tsv','arm threshold original lineage overlap original_only lineage_only',swaps)
    dump(out/'lineage321.tsv',k0+'gene ctrl_UMI loss_UMI ctrl_positive loss_positive ctrl_CPM loss_CPM before restricted adjusted pooled',rows)
    dump(out/'contrast321.tsv',k0+'numerator denominator ctrl loss before restricted adjusted pooled',rat)
if __name__=='__main__':run(Path(sys.argv[1]))
