"""Public P17 hippocampal nuclei. Run unassigned287.py OUT from root.
No external cell atlas or imputation. Each deposited arm is one pool.
"""
from nucleus276 import load,Path,np,sys
from interaction249 import dump
def run(out):
    tx='SYT2 CPLX1 LHX6 ARX DLX1 DLX2 DLX5 DLX6 ERBB4 PVALB SST SLC6A1 SLC17A6 SLC17A8 SATB2 PROX1 WFS1 GRIK4 DCX SOX11 RBFOX3 SNAP25 SYT1 ELAVL3'
    genes,z,d,ko,m,u,s=load(tx.split())
    def hit(names,n=1):
        return ((z[:,[genes.index(g)for g in names.split()]]>0).sum(1)>=n)
    live=d>=500
    limits=np.stack([a.sum(1)for a in m.values()],1)
    assert list(m)==['exc','inh','astro','oligo']
    unknown=live&~u
    inc=(limits[:,1]>=1)
    alt=hit('LHX6 ARX DLX1 DLX2 DLX5 DLX6 ERBB4 PVALB SST SLC6A1',2)
    excited=hit('SLC17A6 SLC17A8 SATB2 PROX1 WFS1 GRIK4',1)
    neuro=hit('RBFOX3 SNAP25 SYT1 ELAVL3 DCX SOX11')
    state=np.select([(limits>=2).sum(1)>1,inc,alt,excited,neuro],['conflict','one_inh','alt_inh','exc_flag','neuron_flag'],default='other')
    rows=[];props=[];con=[]
    for gene in ['SYT2','CPLX1']:
        g=z[:,genes.index(gene)]
        for field in ['conflict','one_inh','alt_inh','exc_flag','neuron_flag','other','all']:
            mask=unknown&(True if field=='all' else state==field)
            for k,arm in [(~ko,'ctrl'),(ko,'ko')]:
                use=mask&k;t=g[use];support=d[live&k].sum()
                rows.append([gene,field,arm,sum(use),d[use].sum(),sum(t>0),t.sum(),t.max(initial=0),np.sort(t)[-5:].sum(),t.sum()*1e6/support,sum(inc[use]*t),sum(alt[use]*t),sum(excited[use]*t),sum(neuro[use]*t)])
        for label,flag in [('any_inh',inc|alt),('any_exc',excited),('any_neuron',neuro),('none',(limits.sum(1)==0)),('one',(limits.sum(1)==1)),('DcxSox11',hit('DCX SOX11')),('identity_clash',(limits>=2).sum(1)>1),('weak',(limits>=2).sum(1)==0)]:
            parts=[]
            for arm in [~ko,ko]:
                f=arm&unknown&flag
                parts+= [f.sum(),g[f].sum(),1e6*g[f].sum()/d[arm&live].sum()]
            props.append([gene,label,*parts,parts[-1]-parts[2]])
        for floor in [500,1000,2000,5000]:
            anygroup=unknown&(d>=floor)
            for label,y in [('all',anygroup),('inh',anygroup&(inc|alt)),('unmarked',anygroup&~(inc|alt))]:
                if not all(np.any(y&arm) for arm in (~ko,ko)):continue
                for n in [1,5,10]:
                    h=np.searchsorted(np.quantile(d[y],np.arange(1,n)/n),d)
                    counts=np.array([np.bincount(h[y&arm],minlength=n)for arm in (~ko,ko)])
                    shared=counts.min(0)
                    if shared.sum()==0:continue
                    for cap in [100000,1]:
                        raw=[];means=[]
                        for arm,ct in zip([~ko,ko],counts):
                            f=y&arm;wt=shared[h[f]]/ct[h[f]]/shared.sum()
                            raw.append(g[f].sum());means.append(np.sum(wt*np.minimum(cap,g[f])/d[f])*1e6)
                        con.append([gene,floor,label,n,cap,shared.sum(),*raw,*means,means[1]/means[0]if means[0] else np.nan])
    dump(out/'unassigned287.tsv','gene label arm nuclei depth positive umi max_umi top5_umi pooled_cpm_contribution umi_inc umi_alt umi_exc umi_neuro',rows)
    dump(out/'flags287.tsv','gene check n_ctrl umi_ctrl cpm_ctrl n_ko umi_ko cpm_ko delta',props)
    dump(out/'floor287.tsv','gene floor subset bands cap support raw_ctrl raw_ko cpm_ctrl cpm_ko ratio',con)
if __name__=='__main__':run(Path(sys.argv[1]))
