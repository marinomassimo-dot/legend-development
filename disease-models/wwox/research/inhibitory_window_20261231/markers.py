"""Public mouse tissue only. Aggregate junction read proxies, within-panel references."""
from mates import read,save,Path,defaultdict,old,sys
import numpy as np
genes='Cplx1 Cplx2 Syt1 Syt2 Syt7 Doc2a Doc2b Syn1 Snap25 Pvalb Gad1 Gad2 Slc32a1 Slc6a1 Cck Nptn Kcnc1 Kcnc2 Gabrg2 Atp6v0a1'.split()
ref={'RPM':['reads'],'inhibitory':['Gad1','Gad2','Slc32a1'],'fast':['Pvalb','Kcnc1','Kcnc2'],'complexin':['Cplx2'],'general':['Syn1','Syp','Sv2a']}
def run(out,tag):
    folder=old if tag=='r1' else out
    meta=read(folder/('qc.tsv'if tag=='r1'else tag+'qc.tsv'))
    tab=read(folder/('shared.tsv'if tag=='r1'else tag+'genes.tsv'))
    rows=[]
    for q in ['n','high']:
        xx=defaultdict(dict)
        for t in tab:xx[t['srr']][t['gene']]=int(t[q])
        for r in meta:xx[r['srr']]['reads']=int(r['reads'])
        for order in ['1','2']:
            u=sorted([t for t in meta if t['run_order']==order],key=lambda t:t['gsm'])
            assert [v['label']for v in u]==['WT']*5+['P47T']*5
            gm=lambda x:np.exp(np.mean(np.log(x),axis=-1))
            for g in genes:
                for k,refs in ref.items():
                    a=np.array([[xx[v['srr']].get(r,0)for r in [g,*refs]]for v in u])
                    lo=a.min()
                    key=[q,order,g,k,lo]
                    if lo==0:
                        rows.append(key+['-']*7)
                        continue
                    den=gm(a[:,1:])
                    x=a[:,0]/den*(1e6 if k=='RPM'else 1)
                    fold=lambda t:gm(t[5:])/gm(t[:5])
                    omit=[gm(np.delete(x[5:],j-5) if j>=5 else x[5:])/gm(np.delete(x[:5],j)if j<5 else x[:5])for j in range(10)]
                    rows.append(key+list(np.round([gm(x[:5]),gm(x[5:]),fold(x),min(omit),max(omit),omit[4],fold(den/np.array([xx[v['srr']]['reads']for v in u]))],5)))
    save(out/(tag+'markers.tsv'),'quality order gene ref min_count WT P47T ratio omit_low omit_high F4_out ref_per_read_ratio',rows)
if __name__=='__main__':
    for tag in sys.argv[2:]:run(Path(sys.argv[1]),tag)
