"""Descriptive effects on signals selected by quality and retention only. No redox potential estimate."""
from ion_effects import *
def main(d,doc):
    samples=sample(d)
    terms=table(Path('redox_peak_areas.tsv'));results=[];cross=[];vectors={}
    rows=[];products=[]
    for sh,tags in [(5,['544','1751']),(8,['246','1741'])]:
        for r in supplement(doc,sh):
            if r.get('A') not in tags:continue
            assert 'Glutathione' in r['D']
            rows.append([sh-1,r['A'],r['B'],r['C'],r.get('F','absent'),r['J'],r['I'],r['S'],r['R']])
    assert len(rows)==4
    for pol in ['neg','pos']:
        names=sorted(k for k in mapping(d,pol)if 'Exp'in k)
        labels=[samples[n] for n in names]
        u={}
        for i in terms:
            if i['mode']==pol:u.setdefault((i['ion'],int(i['peak'])),{})[i['assay']]=i
        # use the shared late feature with matching charge states within 10 s of each other and across modes.
        late={i for i in u if i[0]=='GSSG_2' and abs(float(u[i][names[0]]['rt'])-782)<10}
        assert len(late)==1
        for window in ('area','mass2','mass10','width6','width15','TIC'):
            x={k:np.array([float(v[n]['area' if window=='TIC' else window])/(float(v[n]['TIC']) if window=='TIC' else 1)for n in names])for k,v in u.items()}
            keep={'GSH':x['GSH_1',1],'late_disulfide':x[next(iter(late))]}
            if ('GSSG_2',1) not in late:keep['early_isobar']=x['GSSG_2',1]
            if np.all(keep['late_disulfide']>0):keep['reduced_over_disulfide']=keep['GSH']/keep['late_disulfide']
            for k,y in keep.items():
                if window=='area':vectors[pol,k]=y
                for bg in ['LacZ','AB42']:
                    for v in ['KD','gain']:
                        a,b=groups(labels,v,bg)
                        results.append([pol,k,window,v,bg,*test(y,a,b)])
    for pol,k in vectors:
        if pol=='neg' and ('pos',k) in vectors:
            x,y=vectors[pol,k],vectors['pos',k]
            cross.append([k,len(x),cor(x,y),*[cor(x[i:i+10],y[i:i+10]) for i in range(0,40,10)]])
    targets={'CysGly':exact('C5H10N2O3S')+H,'Cys_fragment':exact('C2H5NS')+H,'C5H6N':exact('C5H5N')+H,'C4H6NO':exact('C4H5NO')+H}
    for r in table(Path('redox_ms2_top.tsv')):
        if r['ion']!='GSH_1' or r['mode']!='pos':continue
        for k,m in targets.items():
            mz=float(r['product'])
            if abs(mz/m-1)<1e-5:products.append([r['scan'],k,m,mz,(mz/m-1)*1e6,r['relative']])
    save('redox_published.tsv','table peak mz rt standard log_main adjusted_main log_LacZ log_AB42',rows)
    save('redox_products.tsv','scan compatible_mass expected observed ppm relative',products)
    save('redox_effects.tsv','mode feature window perturbation background fold drop_min drop_max allocations as_extreme median_fold',results)
    save('redox_cross.tsv','feature samples overall KD_LacZ KD_AB42 gain_LacZ gain_AB42',cross)
if __name__=='__main__':main(*map(Path,sys.argv[1:]))
