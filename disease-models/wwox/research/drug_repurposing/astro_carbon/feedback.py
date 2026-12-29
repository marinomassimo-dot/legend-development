"""One pool each. Receiving cell and astrocyte profiles, no genotype uncertainty estimate."""
from pathlib import Path
import numpy as np
from balance import overlap,st,make,sample
from stage import e
import sys
genes='Slc6a11 Slc6a1 Slc6a13 Abat Aldh5a1 Adora1 Slc38a1 Slc38a2 Gls Glul Slc38a3 Atp1a2 Slc25a4 Slc25a5 Slc25a31 Slc25a24 Slc25a3 Atp5a1 Atp5b Pcx Pcca Pccb Gpt2 Mpc1 Mpc2 Etfa Etfb Etfdh Acadm Mdh2 Cs Vdac1 Tomm20 Ndufs1 Slc1a2 Slc1a3'.split()
extra='Lhx6 Nkx2-1 Erbb4 Sox6 Kcnc1 Kcnc2 Syt2 Syt1 Rbfox3 Dcx Sox11 Prox1 Wfs1 Grik4 Calb1 Sst Vip Reln Pvalb'.split()
st.test=sorted(set(st.test+genes+extra))
def gate(d,m,h,cell,policy):
    n=d-m['Ttr']
    if cell=='astro':
        initial=np.zeros(len(d),bool);initial[sample((d,m,h))]=True
        if policy=='clean':initial&=(h['flags']==0)&(h['p']==0)
        if policy=='noTtr':initial&=m['Ttr']==0
        if policy=='wide':initial=(h['line']>=2)&(h['p']<=1)&(h['flags']<=1)
        return initial&(n>=500),make(d,m,h,'base' if policy=='basic' else 'full')
    pos=m['Rbfox3']>0
    inhibitory=cell in ('inh','MGE','PV')
    group='inh' if inhibitory else 'ex'
    other='ex' if inhibitory else 'inh'
    selection=(n>=500)&(h[group]>=2)&(h[other]==0)
    selection&=(h['ast']+h['vas']+h['ol']+h['im']==0)&(h['p']==0)
    if policy=='wide':
        selection=(n>=500)&(h[group]+pos>=2)&(h[other]==0)&(h['line']<=1)&(h['p']<=1)
    if cell=='MGE':selection&=(m['Lhx6']>0)&(m['Sst']==0)
    if cell=='PV':selection&=(m['Pvalb']>0)
    if policy=='clean':selection&=(h['line']==0)&(h[group]==3)
    if policy=='noTtr':selection&=m['Ttr']==0
    z=np.log2(np.maximum(1,n))
    x=[z,z*z,h[group],pos]
    if policy!='basic':
        x.extend([np.log1p(m['Ttr']),m['Ttr']>0,h['line'],h['stress'],h['early']])
        markers='Sst Vip Reln Lhx6 Erbb4 Pvalb Sox6' if inhibitory else 'Prox1 Calb1 Grik4 Wfs1'
        for g in (e.tags[group]+' '+markers+' Dcx Sox11 Syt1').split():
            x.append(m[g]>0)
    return selection,np.column_stack(x)
def main(F):
    arms=st.prepare(F);rows=[];comp=[]
    assert not set(genes)&set(sum(st.stages(F).values(),[]))
    for pol in ['basic','full','wide','clean','noTtr']:
        ratios={}
        for cell in ['astro','ex','inh','MGE','PV']:
            arrays=[gate(*a,cell,pol) for a in arms]
            num=[int(i.sum()) for i,_ in arrays]
            if min(num)<2:continue
            y=np.repeat([0,1],num)
            w,imb=overlap(np.concatenate([x[i] for i,x in arrays]),y)
            ess=1/(w**2).sum(axis=1)
            def vals(g):
                return np.concatenate([((d-m['Ttr']) if g=='depth' else m[g])[i] for (d,m,h),(i,x) in zip(arms,arrays)])
            n=vals('depth')
            for g in genes:
                u=vals(g)
                tot=[int(u[y==k].sum()) for k in (0,1)]
                if not max(tot):continue
                peaks=np.max(w*u,axis=1)/np.maximum(1e-10,w@u)
                rate=1e6*(w@u)/(w@n)
                eq=1e6*w@(u/n)
                det=w@(u>0)
                ratio=e.safe(rate[1],rate[0])
                ratios[(cell,g)]=(ratio,tot)
                rows.append([pol,cell,g,*num,*np.round(ess,2),round(imb,5),*tot,
                             *np.round(rate,4),ratio,e.safe(eq[1],eq[0]),*np.round(peaks,4),*np.round(det,4)])
        for group in ['inh','MGE','PV']:
            for g in genes:
                if (group,g) not in ratios or ('ex',g) not in ratios:continue
                a,ac=ratios[group,g];b,bc=ratios['ex',g]
                if min(*ac,*bc)>0:comp.append([pol,group,g,*ac,*bc,a,b,round(a/b,5)])
    e.save('feedback','policy class gene ref_n loss_n ess_ref ess_loss smd ref_umi loss_umi ref_cpm loss_cpm ratio equal_cell max_ref max_loss detected_ref detected_loss',rows)
    e.save('receivers','policy group gene ref_inh loss_inh ref_ex loss_ex ratio_inh ratio_ex relative',comp)
if __name__=='__main__':main(Path(sys.argv[1]))
