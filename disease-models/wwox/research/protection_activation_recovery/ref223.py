"""Prepare cell profiles from a pinned, independent reference.
python3 ref223.py PUBLIC_M1_V1_CACHE OUT
"""
import exon184 as ex
from bound222 import *
from collections import Counter
def save(out,k,header,rows):
    write_table(out/(k+Path(__file__).stem[-3:]+'.tsv'),header,[[('NA' if not np.isfinite(t) else round(float(t),7)) if isinstance(t,(float,np.floating)) else t for t in r]for r in rows])
def load_extra(cache):
    meta=ex.columns(cache)
    ex.genes=sorted(set(ex.genes+('Slc6a1 Slc6a11 Syt1 Syt2 Syt9 Cplx1 Cplx2 Reln Calb1 Calb2 Htr3a Lhx6 Erbb4 Sst Lamp5 Sncg Kcnc3 Kcnc4 Kcnma1 Kcnmb4 Kcnab1 Rfk Flad1 Pnpo Pdxk Pdxp Plpbp Prosc Alpl Aldh7a1 Abat Aldh5a1 Gls Slc38a3 Slc6a8 Slc25a51 Gabrd Gabrg2 Gabrb3 Gabrb2 Gabra1 Gabra5 Slc12a5 Slc12a2 Kcnj3 Kcnj6 Kcnj11 Kcnq2 Kcnq3 Gabbr1 Gabbr2 Atp1a3 Rgs7 Ppp1r9a Dpp6 Dpp10 Lhx8 Rab3a Unc13a Syp Slc17a7 Slc1a2 Atp1a2 Dld Ogdh Mdh2 Cs Gpt2 Gpt Got2 Mpc1 Mpc2 Slc25a22 Slc25a12 Sdhb Sdha Hcn1 Hcn2 Hcn4 Scn1a Atp2b2 Atp2b3 Nptn Adora1 Adk Nt5e Slc29a1 Slc29a2 Entpd1 Panx1 Gja1 Gjb6 Slc25a25').split()))
    depth,sel=ex.counts(cache,meta)
    assert all(g in sel for g in genes)
    np.savez_compressed(cache/'sample223.npz',depth=depth,**sel)
def run(cache,out):
    meta=ex.columns(cache)
    data=np.load(cache/'sample223.npz');dep=data['depth']
    ix=ex.match(meta);donor=np.array([r['donor_id']for r in meta]);c=np.array([r['cell_subclass']for r in meta])
    g=[*genes,*sorted(set(data.files)-set(genes)-{'depth'})]
    y=np.stack([data[z]for z in g],axis=1)
    profiles=[];rows=[]
    for area in ex.areas:
        sel=ix[area,'IN'];sel=sel[dep[sel]>0]
        other=~np.isin(c[sel],['Pvalb','Sst','Vip'])
        for key in ['Pvalb','Sst','Vip','Other',*sorted(set(c[sel][other])),'EX']:
            j=(ix[area,'EX'] if key=='EX' else sel[other if key=='Other' else c[sel]==key])
            j=j[dep[j]>0]
            donors=sorted(set(donor[j]))
            n=y[j].sum(0)
            rows.extend([[area,key,len(j),len(donors),k,n[i],(y[j,i]>0).sum(),n[i]/y[sel,i].sum()if y[sel,i].sum() else np.nan]for i,k in enumerate(g)])
            pooled=n/dep[j].sum()
            cells=(y[j]/dep[j,None]).mean(0)
            average=np.mean([y[h].sum(0)/dep[h].sum()for h in [j[donor[j]==d]for d in donors]],0)
            for k,v in zip(['reads','cells','donors'],[pooled,cells,average]):
                profiles.append([area,key,k,len(j),len(donors),*list(1e6*v)])
    save(out,'profiles','area subclass mode n donors '+' '.join(g),profiles)
    save(out,'capture','area subclass n donors gene reads positives rel_inh',rows)
if __name__=='__main__':
    folder,out=map(Path,sys.argv[1:])
    load_extra(folder);run(folder,out)
