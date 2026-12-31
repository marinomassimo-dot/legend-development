"""Public P17 mouse transcript estimates for the two complete Adk products."""
from link41 import seqs
from partners import coding
from ordinals import save
from pathlib import Path
import csv,gzip,itertools,sys,hashlib,math
from statistics import geometric_mean as gm
def run(folder,adk):
    p=coding(folder/'Mus_musculus.GRCm38.92.gtf.gz','Adk')
    paths={'L':'ENSMUST00000045376.10','S':'ENSMUST00000224069.1'}
    assert p[paths['L']]['coding_path'].split(',')[1:]==p[paths['S']]['coding_path'].split(',')[1:]
    seq={t:s for t,s in seqs(next(folder.glob('Mus*cdna*.gz'))) if t in {v.split('.')[0]for v in paths.values()}}
    code=dict(zip((''.join(x)for x in itertools.product('TCAG',repeat=3)),'FFLLSSSSYY**CC*WLLLLPPPPHHQQRRRRIIIMTTTTNNKKSSRRVVVVAAAADDEEGGGG'))
    a=[];b=[];c=[]
    for i,(tag,t)in enumerate(paths.items(),1):
        ref=''.join((adk/('P55264-%s.fasta'%i)).read_text().splitlines()[1:])
        assert len(ref)*3==p[t]['cds_nt']
        s=seq[t.split('.')[0]]
        hits=[]
        for j in range(3):
            u=''.join(code.get(s[n:n+3],'?')for n in range(j,len(s)-2,3))
            if ref+'*'in u:hits.append(3*u.index(ref+'*')+j)
        assert len(hits)==1,(tag,hits)
        a.append([tag,t,len(ref),hits[0],p[t]['coding_path'].split(',')[0],hashlib.sha256(ref.encode()).hexdigest()])
    for acc,groups in [('GSE158681',[('hip_S','S_Ctrl_','S_KO_'),('hip_N','N_Ctrl_','N_KO_'),('hip_global','WT_','KO_')]),('GSE158682',[('ctx_S','CRTX_S_Ctrl_','CRTX_S_KO_')])]:
        with gzip.open(next(folder.glob(acc+'*gz')),'rt')as f:
            r=csv.DictReader(f,delimiter='\t')
            names=r.fieldnames[3:]
            obs={v['Name']:v for v in r if v['Name'] in p}
        for name,ctrl,loss in groups:
            samples=[n for n in names if n.startswith((ctrl,loss))]
            data={}
            for n in samples:
                l,h=[float(obs[t][n])for t in paths.values()]
                rest=sum(float(obs[t][n])for t in obs if t not in paths.values())
                b.append([acc,name,n,l,h,rest])
                data[n]=[l,h,h/l,l+h,h/(l+h)]
            for j,label in enumerate(['L','S','S_L','sum_LS','share_S']):
                def center(group,skip=None):return gm(data[n][j] for n in samples if n.startswith(group)and n!=skip)
                cc,kk=center(ctrl),center(loss)
                om=[center(loss,n)/center(ctrl,n)for n in samples]
                ratio=[data[k][j]/data[t][j]for k in samples if k.startswith(loss)for t in samples if t.startswith(ctrl)]
                c.append([name,label,cc,kk,kk/cc,min(om),max(om),sum(x<1 for x in ratio),len(ratio)])
    save('kinase_id.tsv','class transcript aa start0 first_cds reference_sha256',a)
    save('kinase_tpm.tsv','study model library L S other_CDS',b)
    save('kinase_balance.tsv','model variable C K fold omit_min omit_max lower pairs',c)
if __name__=='__main__':run(*map(Path,sys.argv[1:]))
