"""Empirical C-terminal sequence check only. No functional annotation inferred from a match."""
from tools_vt import *
import numpy as np,json,gzip
def run(files,folder):
    rows=[];tests=[];unit=[];qc=[];m={}
    for s,k,i in [('NCOA7','NP_861447.3',777),('OXR1','BC032710.2',598),('OXR1','NP_001185462.1',704)]:
        path=folder/(k+'.fa');u=''.join(path.read_text().splitlines()[1:])
        x=u[i-1:]
        qc.append([s,k,i,len(u),len(x),sha(path),hashlib.sha256(x.encode()).hexdigest()])
        for sp in ('human','mouse'):
            a=json.loads((folder/'panel'/(sp+'_paths.json')).read_text())
            sel={}
            for t,b in a.items():
                if b['g']!=s:continue
                den=len(x);y=b.get('pep','')or''
                ok=bool(b['complete']and y.startswith('M')and not set('*?')&set(y))
                v=sum(q==p for q,p in zip(x[::-1],y[::-1]))/den
                rows.append([sp,s,k,t,len(y),int(ok),v,int(x in y),int(y.endswith(x))])
                sel[t]=(len(y) if ok else 0,v)
            if sp=='mouse':m[s,k]=sel
    write('domain_refs','gene source start end size file_sha fragment_sha',qc)
    write('domain_paths','species gene ref path residues full tail_identity exact_internal exact_tail',rows)
    targets=set(t for q in m.values() for t in q)
    for acc,prefix in [('GSE158681',[('Syn_H','S_Ctrl_','S_KO_'),('Nestin_H','N_Ctrl_','N_KO_'),('global_H','WT_','KO_')]),('GSE158682',[('Syn_C','CRTX_S_Ctrl_','CRTX_S_KO_')])]:
        fn=next((files/'geo'/acc).glob('*TPM_Table.txt.gz'))
        with gzip.open(fn,'rt')as f:
            data=csv.reader(f,delimiter='\t');names=next(data)[3:]
            val={a[0]:np.array(a[3:],float) for a in data if a[0] in targets}
        assert val.keys()==targets
        for site,c,k in prefix:
            ii=[j for p in (c,k) for j,a in enumerate(names)if a.startswith(p)]
            nc=sum(a.startswith(c)for a in names)
            group=np.arange(len(ii))<nc
            for (g,r),p in m.items():
                den=sum(val[t]for t in p)[ii]
                for typ,cond in [('all',lambda l,v:True),('terminal',lambda l,v:l>0 and v>=.90),('terminal_short',lambda l,v:0<l<300 and v>=.90),('terminal_long',lambda l,v:l>=300 and v>=.90)]:
                    models=[t for t,(l,v) in p.items() if cond(l,v)]
                    x=sum(val[t] for t in models)[ii]
                    def fold(y,sel):
                        u=y[group&sel].mean()
                        return y[~group&sel].mean()/u if u>0 else np.nan
                    full=np.ones(len(x),bool)
                    oo=[fold(x,np.arange(len(x))!=i)for i in range(len(x))]
                    tests.append([site,g,r,typ,len(models),x[group].mean(),x[~group].mean(),fold(x,full),min(oo),max(oo),fold(x/den,full)])
                    unit.extend([[site,g,r,typ,names[j],v]for j,v in zip(ii,x)])
    write('domain_effect','region gene ref models n_paths ctrl loss fold omit_min omit_max ratio_of_shares',tests)
    write('domain_units','region gene ref models library tpm',unit)
if __name__=='__main__':run(*map(Path,sys.argv[1:]))
