"""Public expression checks. Supply the GEO folder's parent as argument."""
from pathlib import Path
import numpy as np,sys,gzip,csv,hashlib,re
from collections import defaultdict
from synphys import write
P=Path(__file__).parent.resolve()
F=Path(sys.argv[1])
modules=dict(presyn='Syp Sv2a Vamp2 Syn1', release='Syt2 Cplx1 Unc13a Cacna1a', active='Rims1 Rims2 Bsn Pclo',
 sodium='Scn1a Scn8a Scn1b Ank3',kv='Kcnc1 Kcnc2', neuron='Tubb3 Map2 Rbfox3',
 target='Gabra1 Gabrb2 Gabrg2 Gphn', transport='Slc12a5 Slc4a10 Slc4a8',
 girk='Kcnj3 Kcnj6', supply='Ckb Ckmt1 Slc6a8 Slc16a7 Mpc1 Mpc2',
 synth='Gad1 Gad2 Slc32a1',axon='Cntnap1 Cntn1 Nfasc Sptbn4')
focus='Syt2 Syt1 Kcnc1 Kcnc2 Cplx1 Unc13a Cacna1a Scn1a Slc12a5 Slc12a2 Slc4a10 Adora1 Kcnj3 Kcnj6 Gabra1 Gphn Atp1a3 Atp1b1 Ckb Ckmt1 Slc6a8 Slc16a7 Mpc1 Mpc2 Pvalb Wwox'.split()
targets=set(focus+' '.join(modules.values()).split())
files={}
def op(p):
    files[p.name]=hashlib.sha256(p.read_bytes()).hexdigest()
    return gzip.open(p,'rt')
def panels(z):
    for k,v in modules.items():
        if all(g in z for g in v.split()):
            z[k]=sum(z[g] for g in v.split())
def bulk(refs=('unit','neuron','presyn','synth','active')):
    ann={}
    with op(F/'coordination/GC_220_ISOFORMS_20261217/source/r92.gtf.gz') as f:
        for r in f:
            if '\ttranscript\t' not in r or 'gene_name "' not in r or r.split('gene_name "',1)[1].split('"',1)[0] not in targets:continue
            a=dict(re.findall(r'(\w+) "([^"]+)"',r))
            if a['transcript_biotype']=='protein_coding' and not any(k in r for k in ('cds_start_NF','cds_end_NF')):
                ann[a['transcript_id']+'.'+a['transcript_version']]=a['gene_name']
    out=[]
    for acc,cols,groups in [
        ('GSE158681',3,[('Syn_H','S_Ctrl_','S_KO_'),('N_H','N_Ctrl_','N_KO_'),('global_H','WT_','KO_')]),
        ('GSE158682',3,[('Syn_C','CRTX_S_Ctrl_','CRTX_S_KO_')]),
        ('GSE156243',1,[('Org','cwt','cko')]),
        ('GSE215425',2,[('P47T_'+g,g+'_WT',g+'_P47T') for g in ('HPC','PFC','CTX','CB')])]:
        path=(next((F/'geo'/acc).glob('*TPM_Table.txt.gz')) if cols==3 else next((F/'geo'/acc).glob('*count_table.txt.gz')) if cols==1 else F/'deepening_downloads/gse215425/GSE215425_processed_data.csv.gz')
        with op(path) as f:
            rd=csv.reader(f,delimiter='\t')
            labs=next(rd)[cols:]
            z=defaultdict(lambda:np.zeros(len(labs)))
            total=np.zeros(len(labs))
            for r in rd:
                g=ann.get(r[0]) if cols==3 else r[cols-1].capitalize()
                if cols==3 and not g:continue
                a=np.array(r[cols:],float)
                total+=a
                if g in targets:z[g]+=a
        if cols!=3:
            for g in z:z[g]*=1e6/total
        panels(z)
        z['unit']=np.ones(len(labs))
        for name,c,k in groups:
            ref=[i for i,l in enumerate(labs) if l.startswith(c)]
            loss=[i for i,l in enumerate(labs) if l.startswith(k)]
            assert min(len(ref),len(loss))>=2
            for key in focus+list(modules):
                if key not in z:continue
                for denom in refs:
                    if key==denom or denom not in z or min(z[denom][ref+loss])<=0:continue
                    a,b=[z[key][ii]/z[denom][ii] for ii in [ref,loss]]
                    if min(a.mean(),b.mean())<=0:continue
                    loo=[np.delete(b,j).mean()/a.mean() for j in range(len(b))]
                    loo.extend(b.mean()/np.delete(a,j).mean() for j in range(len(a)) if np.delete(a,j).sum()>0)
                    out.append([name,key,denom,len(a),len(b),float(a.mean()),float(b.mean()),float(b.mean()/a.mean()),float(min(loo)),float(max(loo)),len(loo)])
    write('bulk','region numerator ref control_n loss_n control_mean loss_mean fold omit_low omit_high n_omit',out)

def nuclei(refs=('depth','presyn','active'),joint=None):
    sys.path.insert(0,str(P.parent/'gsh_entry'))
    import entry as e
    e.genes=sorted(targets|set('Lhx6 Erbb4 Sox6 Ttr Sst Vip Reln Dcx Sox11 Prox1 Wfs1 Grik4 Calb1'.split()))
    sources=[]
    arms=[e.read(F,k,sources) for k in ('ctrl','ko')]
    files.update(sources)
    out=[]
    for cell in ['inh','MGE','PV','ex']:
        for strict in (True,False):
            labels=[]
            for d,m,h in arms:
                panels(m)
                inh=cell!='ex'
                group,other=('inh','ex') if inh else ('ex','inh')
                v=d-m['Ttr']
                sel=(v>=500)&(h[group]>=2)&(h[other]==0)
                if strict:sel&=(h['ast']+h['vas']+h['ol']+h['im']==0)
                if cell=='PV':sel&=(m['Pvalb']>0)
                if cell=='MGE':sel&=(m['Lhx6']>0)&(m['Sst']==0)
                labels.append(np.flatnonzero(sel))
            for match in ['raw','depth','state','subtype']:
                blocks=[]
                for (d,m,h),ix in zip(arms,labels):
                    groups=defaultdict(list)
                    for i in ix:
                        key=[]
                        if match!='raw':key+=[int(2*np.log2((d[i]-m['Ttr'][i])/500))]
                        if match in ('state','subtype'):key+=[int(h['early'][i]>0),int(h[group][i])]
                        if match=='subtype':
                            extra='Sst Vip Lhx6 Pvalb' if inh else 'Prox1 Calb1 Wfs1 Grik4'
                            key.extend(int(m[g][i]>0) for g in extra.split())
                        groups[tuple(key)].append(i)
                    blocks.append(groups)
                shared=sorted(set(blocks[0])&set(blocks[1]))
                if not shared:continue
                sizes={s:min(len(b[s]) for b in blocks) for s in shared}
                rows=[]
                for b,(d,m,h) in zip(blocks,arms):
                    w=np.zeros(len(d))
                    for s in shared:w[b[s]]=sizes[s]/len(b[s])
                    m['depth']=d-m['Ttr']
                    rows.append((w,m))
                if joint:joint(cell,strict,match,rows)
                for g in focus+list(modules):
                    if g in ('Rbfox3','Pvalb','synth'):continue
                    for den in refs:
                        if den==g:continue
                        data=[]
                        for w,m in rows:
                            hits=(w>0)&(m[g]>0)
                            a=w*m[g]
                            n=w@m[den]
                            data.append([int((w>0).sum()),float(w.sum()**2/(w@w)),int(hits.sum()),int(m[g][hits].sum()),float(a.max()/a.sum()) if a.sum() else 'NA',float(a.sum()/n) if n else None])
                        u,v=[a[-1] for a in data]
                        fold=v/u if u and v is not None else 'NA'
                        out.append([cell,int(strict),match,g,den,*map(len,labels),sum(sizes.values()),*data[0],*data[1],fold])
    write('pools','class strict match numerator ref eligible_c eligible_l weight n_c ess_c positive_c umi_c share_c rate_c n_l ess_l positive_l umi_l share_l rate_l fold',out)
if __name__=='__main__':
    bulk()
    nuclei()
    expected={r['file']:r['sha256'] for r in csv.DictReader(open(P.parent/'astro_carbon/inputs.tsv'),delimiter='\t')}
    assert files==expected
