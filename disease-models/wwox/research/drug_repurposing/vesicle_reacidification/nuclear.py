"""One P17 hippocampal pool per genotype. No comparisons between nuclei as biological replicates."""
from common import *
import sys
from nuclear_balance import gate
def main(cache):
    mat=np.load(cache/'nuclear.npz')
    z,d,names,arm=(mat[g] for g in ('z','d','names','arm'));names=list(names)
    a='ATP6V0A1'
    def panel(txt):
        ix=[names.index(i) for i in txt.upper().split()]
        assert all(names.count(names[i])==1 for i in ix)
        return z[ix].astype(float)
    v=panel(a)[0]
    react=panel('Gfap Vim')
    ref={'exc':'Slc17a7 Camk2a Satb2','inh':'Gad1 Gad2 Slc32a1','astro':'Aqp4 Aldh1l1 Slc1a3 Glul','oligo':'Sox10 Olig2 Mog Plp1','micro':'C1qa Tmem119 P2ry12 Cx3cr1','endo':'Cldn5 Flt1 Pecam1 Kdr'}
    def div(x,y):return x/y if y else np.nan
    rows=[];sens=[];tr=[]
    for extended in [0,1]:
        cl={**ref}
        if extended:
            cl['exc']+=' Rbfox3';cl['inh']+=' Dlx1 Dlx2 Lhx6 Erbb4'
        for minpos in [1,2]:
            gates={k:(panel(t)>0).sum(0)>=minpos for k,t in cl.items()}
            # With broad neuronal marker RBFOX3, relabel overlap between two neuronal types.
            count=sum(gates.values())
            masks={k:m&(count==1) for k,m in gates.items()}
            masks['dual_neuron']=gates['exc']&gates['inh']&(count==2)
            masks['mixed']=(count>1)&~masks['dual_neuron']
            masks['unclassified']=count<1
            assert np.all(sum(masks.values())==1)
            for floor in [0,2000]:
                both=[]
                for b in (0,1):
                    keep=(arm==b)&(d>=floor)
                    gtot=v[keep].sum()
                    def calc(m):
                        t=m&keep
                        return [int(t.sum()),int(d[t].sum()),int(v[t].sum()),int((v[t]>0).sum()),div(v[t].sum(),gtot),div(v[t].sum()*1e6,d[t].sum()),int(react[:,t].sum())]
                    nm=masks['exc']|masks['inh']|masks['dual_neuron'];unknown=masks['mixed']|masks['unclassified']
                    for cls,m in {**masks,'all':keep,'neurons':nm}.items():rows.append([extended,minpos,floor,b,cls,*calc(m)])
                    x=calc(nm)[4];y=calc(unknown)[4]
                    both.append((x,x+y,calc(masks['astro'])[4],calc(masks['astro']&(react.sum(0)>0))[4]))
                def odds(x):return div(x,1-x)
                def delta(x,y):return div(odds(y),odds(x))
                (c,h,ac,rc),(k,j,ak,rk)=both
                sens.append([extended,minpos,floor,c,k,h,j,delta(c,k),delta(h,k),delta(c,j),ac,ak,rc,rk])
    save('allocated.tsv','broad min_markers floor KO class nuclei total_umi a1_umi detected share a1_cpm reactivity_umi',rows)
    save('allocation_sensitivity.tsv','broad min_markers floor neur_C neur_K neur_maxC neur_maxK OR OR_low OR_high astro_C astro_K react_astro_C react_astro_K',sens)
    metrics={key:panel(p).sum(0) for key,p in dict(a1=a,reactive='Gfap Vim',vesicle='Syp Sv2a Vamp2 Syn1',coat='Cltc Ap2m1',aux='Dnajc6',V1='Atp6v1a Atp6v1b2 Atp6v1c1 Atp6v1d Atp6v1e1 Atp6v1f Atp6v1g1 Atp6v1h',V0other='Atp6v0b Atp6v0c Atp6v0d1',gad='Gad1 Gad2',vgat='Slc32a1',glial=ref['astro']).items()}
    mat0=np.stack(list(metrics.values()))
    test=[]
    for info,w in gate(z,d,names,arm):
        vals=mat0@(1e6*w/d[:,None]);sums=mat0@(w>0)
        for i,k in enumerate(metrics):
            tr.append([*info,k,*sums[i].astype(int),*vals[i],div(vals[i,1],vals[i,0]),*[div(vals[0,j],vals[i,j]) for j in (0,1)],div(div(vals[0,1],vals[i,1]),div(vals[0,0],vals[i,0]))])
        if info[0]!='astro':continue
        for g,mask in [('either',react.sum(0)>0),('neither',react.sum(0)==0),('both',np.all(react>0,axis=0))]:
            for b in (0,1):
                y=w[:,b]*mask
                test.append([*info,g,b,int(np.sum(y>0)),y.sum(),int(v[y>0].sum()),div(np.sum(y*v/d*1e6),y.sum())])
    save('nuclear_a1.tsv','site floor match n_ctrl n_KO support ref UMI_ctrl UMI_KO norm_ctrl norm_KO fold a1_per_ctrl a1_per_KO a1_per_ref_fold',tr)
    save('nuclear_reactivity.tsv','site floor match n_ctrl n_KO support type KO nuclei weight a1_umi a1_cpm',test)
if __name__=='__main__':main(Path(sys.argv[1]))
