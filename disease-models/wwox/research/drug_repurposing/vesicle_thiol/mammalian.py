"""Cross-model check of cytosolic versus mitochondrial reducing systems, bulk only."""
from tools_vt import *
from carrier import data
import numpy as np
def run(files):
    rows=[]
    for group,labs,z,tr,a,b in data(files):
        c,k=[[i for i,n in enumerate(labs) if n.startswith(p)]for p in (a,b)]
        sel=c+k
        assert min(len(c),len(k))>1
        sex=np.array([labs[i].split('_')[-1][0]if group.startswith('adult') else 'all' for i in sel])
        arm=np.array([int(i in k)for i in sel])
        def effect(y):
            def calc(i):
                ok=np.arange(len(y))!=i
                return 2**np.mean([y[(arm==1)&(sex==s)&ok].mean()-y[(arm==0)&(sex==s)&ok].mean() for s in np.unique(sex)])
            v=[calc(i)for i in range(len(y)) if ((arm==arm[i])&(sex==sex[i])).sum()>1]
            return calc(-1),min(v),max(v)
        symbols='G6PD G6PDX G6PD2 PGD TXN TXN1 TXN2 TXNRD1 TXNRD2 GSR GSS GPX1 GCLC GCLM GPI GPI1 HK1 PGLS ME1 IDH1 TKT TALDO1 NNT MTHFD1 WWOX'.split()
        def get(s):
            if s not in z:return None
            return z[s][sel]
        g6='G6PD' if group.startswith('human') else 'G6PDX'
        tx='TXN' if group.startswith('human') else 'TXN1'
        def gm(words):
            vals=[get(s) for s in words.split()]
            if any(x is None or min(x)<=0 for x in vals):return None
            return 2**np.mean(np.log2(vals),axis=0)
        ref={'all':np.ones(len(sel)), 'synaptic':gm('SYP SYN1 VAMP2 SV2A'),
              'glycolytic':gm('HK1 PGK1 ENO1 PKM'),'redox_alt':gm('IDH1 ME1 MTHFD1'),
              'GSR':get('GSR'),'PGD':get('PGD')}
        for g in symbols+['pair','Txn_pair']:
            y=gm(g6+' PGD') if g=='pair' else gm(tx+' TXNRD1') if g=='Txn_pair' else get(g)
            for name,v in ref.items():
                if name!='all'and g not in ['pair','Txn_pair',g6,'PGD','GSR','GSS','GCLC']:continue
                if y is None or v is None or min(v)<=0 or min(y)<=0:out=[None]*3
                else:out=effect(np.log2(y/v))
                rows.append([group,len(c),len(k),g,name,*out])
    write('mammalian','group n_ctrl n_perturbed target reference ratio omit_min omit_max',rows)
if __name__=='__main__':run(Path(sys.argv[1]))
