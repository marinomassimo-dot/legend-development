"""Check sequence annotation and allocation. No sequence output."""
from pathlib import Path
import sys,hashlib,gzip,csv,collections,re,itertools
from choices import out,rows
from ordinals import save
from statistics import geometric_mean as gm
import numpy as np
def main(ref,embl):
    for line in (out.parent/'inhibitory_window_20261231'/'bulk.sha256').read_text().splitlines():
        h,f=line.split();assert hashlib.sha256((ref/f).read_bytes()).hexdigest()==h
    paths={r['transcript']:int(r['cds_nt'])for r in rows('GB_paths.tsv')if r['ref']=='GRCm38.92'}
    models={n:[k for k,v in paths.items()if v==n*3]for n in [960,844,229]}
    offset=collections.Counter();coding=set();exons=collections.defaultdict(list)
    with gzip.open(next(ref.glob('Mus*gtf.gz')),'rt')as f:
        for l in f:
            if 'gene_name "Gabbr1"' not in l:continue
            r=l.strip().split('\t')
            if r[2] not in ('exon','CDS'):continue
            a=dict(re.findall(r'(\w+) "([^"]+)"',r[-1]))
            t=a['transcript_id']+'.'+a['transcript_version']
            if t not in paths:continue
            assert r[6]=='+'
            if r[2]=='exon':exons[t].append((int(r[3]),int(r[4])))
            elif t not in coding:offset[t]=int(r[3]);coding.add(t)
    # First CDS start and constitutive exon order verified against annotation.
    dna={}
    with gzip.open(next(ref.glob('Mus*cdna*.gz')),'rt')as f:
        for l in f:
            if l.startswith('>'):t=l[1:].split()[0]
            elif t in paths:dna[t]=dna.get(t,'')+l.strip()
    code=dict(zip((''.join(x)for x in itertools.product('TCAG',repeat=3)),'FFLLSSSSYY**CC*WLLLLPPPPHHQQRRRRIIIMTTTTNNKKSSRRVVVVAAAADDEEGGGG'))
    def translate(s):return ''.join(code[s[k:k+3]]for k in range(0,len(s),3))
    def seq(t):
        span=[p for a,b in sorted(exons[t])for p in range(a,b+1)]
        assert len(span)==len(dna[t])
        k=span.index(offset[t]);s=translate(dna[t][k:k+paths[t]+3])
        assert s[0]=='M'and s[-1]=='*' and '*'not in s[:-1]
        return s[:-1]
    aa,bb=seq(models[960][0]),seq(models[844][0])
    ss=[seq(t)for t in models[229]]
    assert len(set(ss))==1
    assert hashlib.sha256(embl.read_bytes()).hexdigest()=='c6399301c3add9136b0cae92046062627d5828bb181e8953169320d2ee79f980'
    r=embl.read_text()
    assert '210..899'in r
    rat=translate(''.join(re.findall('[acgt]+',r.split('\nSQ')[1].split('\n',1)[1])).upper()[209:899])
    assert len(rat)==230 and rat[-1]=='*'
    def match(a,b):return sum(i==j for i,j in zip(a,b))
    pos=next(i for i,(l,k)in enumerate(zip(aa,ss[0]))if l!=k)
    tail=next(i for i,(l,k)in enumerate(zip(aa[::-1],bb[::-1]))if l!=k)
    save('GB_identity.tsv','mouse_short_forms common_short_start common_long_end same_rat_1_157 same_rat_158_229 total_same_229',
            [[len(ss),pos,tail,match(rat[:157],ss[0][:157]),match(rat[157:],ss[0][157:]),match(rat,ss[0])]])
    levels=[];tests=[]
    for acc,groups in [('GSE158681',[('hip_S','S_Ctrl_','S_KO_'),('hip_N','N_Ctrl_','N_KO_'),('hip_global','WT_','KO_')]),('GSE158682',[('ctx_S','CRTX_S_Ctrl_','CRTX_S_KO_')])]:
        with gzip.open(next(ref.glob(acc+'*gz')),'rt')as f:
            tab=csv.DictReader(f,delimiter='\t')
            names=tab.fieldnames[3:]
            obs={r['Name']:r for r in tab if r['Name']in paths}
        assert set(obs)==set(paths)
        for key in ['TPM','effective']:
            val={k:np.array([float(r[x])for x in names])*(1 if key=='TPM'else float(r['EffectiveLength'])) for k,r in obs.items()}
            a,b,j=[sum(val[t]for t in models[n])for n in [960,844,229]]
            for i,label in enumerate(names):levels.append([acc,label,key,a[i],b[i],j[i],sum(t[i] for t in val.values())])
            for group,left,right in groups:
                c,k=[[i for i,n in enumerate(names)if n.startswith(p)]for p in [left,right]]
                for what,y in {'J':j,'A':a,'B':b,'J_A':j/a,'J_B':j/b,'grouped_B':(j+a)/b,'A_B':a/b,'J_fraction':j/sum(val.values())}.items():
                    def shift(h):return gm(y[i]for i in k if i!=h)/gm(y[i]for i in c if i!=h)
                    om=[shift(i) for i in c+k]
                    tests.append([group,key,what,gm(y[c]),gm(y[k]),shift(None),min(om),max(om),sum(y[i]>y[h]for i in k for h in c),len(c)*len(k)])
    save('GB_allocation.tsv','group unit test control loss fold omit_min omit_max high_pairs total_pairs',tests)
    save('GB_inputs.tsv','source label unit A960 B844 J229 all_CDS',levels)
if __name__=='__main__':main(*map(Path,sys.argv[1:]))
