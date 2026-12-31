"""Re-read all six checked hit files with explicit new boundary denominator rules."""
from tools_vt import *
import numpy as np
from human_recount import effect
from new_panel import groups
from itertools import combinations
old=Path(__file__).resolve().parents[1]/'vesicle_thiol'
def inp(folder):
    cache=folder/'panel';raw=[];rec=[]
    orig=load(old/'archived_counts.tsv','run')
    for num in range(6):
        run='SRR1245354'+str(num)
        li=(cache/(run+'.ok')).read_text().split()
        x=orig[run,]
        assert li[:5]==[x[g]for g in ['run','reads','bases','bytes','archive_md5']]
        assert li[5]==sha(cache/'valid.txt') and li[6]==sha(cache/(run+'.hits'))
        diag=(cache/(run+'.diag')).read_text().split()
        assert diag[:5]==['reads',li[1],'bases',li[2],'ambiguous']
        rec.append([*li,diag[5]])
        r=load(cache/(run+'.hits'),'feature')
        raw.append({k[0]:v for k,v in r.items()})
    assert all(r.keys()==raw[0].keys() for r in raw)
    return rec,raw
def run(folder):
    rec,r=inp(folder)
    write('extension_counts','run reads bases bytes archive_md5 keys_sha256 hits_sha256 ambiguous',rec)
    depth=np.array([float(x[1]) for x in rec])/1e6
    cols=['reads','Q20','five_words','starts']
    overlap=[];saved=[];junc=[];reads=[];hits=[];qt=[]
    before=load(old/'human_unit.tsv','feature run')
    for f in r[0]:
        if (f,rec[0][0]) in before:
            v=[(t[f],before[f,x[0]])for t,x in zip(r,rec)]
            overlap.append([f,sum(a['reads']==b['reads']for a,b in v),max(abs(int(a['reads'])-int(b['reads']))for a,b in v)])
    write('overlap_counts','feature same_reads_of6 max_diff',overlap)
    for c in cols:
        vec=lambda f:np.array([int(t[f][c])for t in r])
        gm=lambda genes:np.exp(np.mean([np.log(vec(f))for f in genes.split()],axis=0))
        denominators={'library':depth}
        if c!='starts':
            for key,ref in [('SV','SYP SYN1 VAMP2 SV2A'),('early','SOX2 SOX11 DCX'),('neuronal','MAP2 TUBB3 RBFOX3'),('pump','ATP6V1A ATP6V0D1'),('inh','GAD1 GAD2 SLC32A1')]:
                if all(vec(f).min()>0 for f in ref.split()):denominators[key]=gm(ref)
            for f in r[0]:
                if ':' in f:continue
                a=vec(f)
                if c=='reads':hits.append([f,*a])
                if min(a)==0:continue
                for k,den in denominators.items():
                    z=effect(np.log2(a/den))
                    qt.append([f,c,k,min(a),*2**np.array(z[:3]),z[-1]])
        for t in tsv('cassettes.tsv'):
            if t['species']!='human':continue
            u,v,s=[vec(t[k])for k in ('entry','exit','skip')]
            for j,k in enumerate(['entry','exit','skip']):reads.append([t['entry'],k,t[k],c,*[u,v,s][j]])
            if c=='starts':continue
            for key,a in [('entry',u),('exit',v),('mean',(u+v)/2)]:
                total=a+s
                if min(total)==0:continue
                fraction=a/total
                out=effect(fraction)
                junc.append([t['gene'],t['entry'],t['bases'],c,key,min(total),fraction[:2].mean(),fraction[2:].mean(),*out])
    unit=' WT1 WT2 KO1 KO2 KO3 KO4'
    write('extension_gene','feature'+unit,hits)
    write('extension_gene_change','feature measure ref min_reads fold omit_min omit_max of15',qt)
    write('extension_reads','event part edge measure'+unit,reads)
    write('extension_share','gene event bases measure summary min_den ctrl loss diff omit_min omit_max of15',junc)
if __name__=='__main__':run(Path(sys.argv[1]))
