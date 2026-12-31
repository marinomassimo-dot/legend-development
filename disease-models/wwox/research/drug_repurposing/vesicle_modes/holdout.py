"""Non-overlapping readouts from prior public inputs. Same nuclei; no external validation."""
import references as rr, paired,prepare, numpy as np
from tools_vt import *
import os,contextlib
network=dict(V1ext='Atp6v1b2 Atp6v1c1 Atp6v1e1',V0ext='Atp6v0b Atp6v0e',assembly='Vma21 Ccdc115 Tmem199',membrane='Ap2m1 Cltc Dnm1 Sh3gl2 Gak',release='Cplx1 Pclo Rims1 Rims2 Unc13a Cacna1a',chloride='Slc12a2 Slc12a5 Slc4a8 Slc4a10',inhibitory='Arhgef9 Gabra2 Lhfpl4 Nlgn2',electrical='Scn1a Scn1b Scn8a',axon='Ank3 Cntn1 Cntnap1 Nfasc',cytoskel='Map2 Tubb3 Rbfox3',ionpump='Atp1a3 Atp1b1',precursor='Slc38a1 Slc38a2 Gls Slc1a1',catabolism='Abat Aldh5a1 Glud1',respiration='Ndufs1 Sdha Atp5a1 Atp5b',pyruvate='Mpc1 Mpc2 Pdha1 Pdk2',NAD='Nmnat2 Sarm1 Nnt',NADPH='G6pdx Pgd Tkt Taldo1 Pgls',GSH='Gss Gclc Gclm Gsr Gpx1',redox='Txn1 Txnrd1 Prdx1 Prdx2 Prdx3 Sod1 Sod2',B6='Pdxk Pdxp Pnpo Plpbp')
def config():
    genes=' '.join(network.values()).split()
    assert len(set(genes))==len(genes) and not set(genes)&(set(rr.refs)|set(' '.join(rr.readouts.values()).split()))
    prepare.features.extend(genes)
    rr.readouts.clear();rr.readouts.update(network)
    paired.panels.update(network)
    paired.measures[:]=prepare.features+list(paired.panels)+['loader','guide','UMI','complexity','mt']
def run(p,prev,mix,d):
    config();t=d/'second'/'ref';t.mkdir(parents=True,exist_ok=True)
    prior=Path.cwd()
    with contextlib.chdir(t):
        prepare.encode(p,prev,mix,t)
        (prior/'holdout_sources.tsv').write_bytes(Path('mix_sources.tsv').read_bytes())
    # Reuse original full population for matching bands and restrict perturbations on saving.
    z=paired.Collection(t/'mix.npz')
    out=[]
    for mode,c in rr.product(('guide','state','coarse','strict'),('I','PV','E')):
        k,w,r=z.match(c,mode,False)
        rr.keep(t,mode,c,z,k,w,r,paired.measures)
        for g in rr.refs:
            mask=k//z.m==list(z.names).index(g)
            a=np.average(r[mask],axis=0,weights=w[mask])
            for term in network:
                b=a[:,paired.measures.index(term)]
                out.append([mode,c,g,term,*b])
        print(mode,c,len(k),flush=True)
    write('holdout_means','mode site guide term assigned NT ST',out)
if __name__=='__main__':run(*map(Path,sys.argv[1:]))
