"""Public transcript decomposition. From data checkout with tissue176 inputs: OUT."""
from tissue176 import Path,sys,np,csv,gzip,re,importlib,READER
from interaction249 import dump
def run(out):
    spec=importlib.util.spec_from_file_location('public_reader',READER)
    r=importlib.util.module_from_spec(spec);spec.loader.exec_module(r)
    p=r.check_inputs()
    labels={}
    with gzip.open(next(a for a in p if a.name.endswith('.fa.gz')),'rt')as f:
        for line in f:
            if line.startswith('>') and re.search(r'gene_symbol:Grin2[ab]\b',line):
                labels[line[1:].split('.')[0]]=(line.split('gene_symbol:')[1].split()[0],line.split('transcript_biotype:')[1].split()[0])
    output=[];tables=[]
    for study,ref,mut in [('GSE158681','S_Ctrl_','S_KO_'),('GSE158682','CRTX_S_Ctrl_','CRTX_S_KO_')]:
        with gzip.open(next(a for a in p if a.name.startswith(study)),'rt')as f:
            x=csv.reader(f,delimiter='\t');h=next(x)
            idx=[i for i,t in enumerate(h)if t.startswith((ref,mut))]
            c=np.array([h[i].startswith(ref) for i in idx])
            codes=[];kinds=[];symbols=[];abundance=[];size=[];eff=[]
            for a in x:
                k=a[0].split('.')[0]
                if k not in labels:continue
                g,t=labels[k]
                codes.append(a[0]);kinds.append(t);symbols.append(g)
                abundance.append([float(a[i])for i in idx]);size.append(float(a[1]));eff.append(float(a[2]))
        assert len(codes)==len(labels)
        a=np.array(abundance)
        s=np.array(symbols)
        allb=a[s=='Grin2b'].sum(0)
        short=np.array(codes)=='ENSMUST00000198283.1'
        assert sum(short)==1 and np.array(eff)[short][0]>0
        for i,k in enumerate(codes):
            y=a[i];total=a[s==s[i]].sum(0)
            output.append([study,k,s[i],kinds[i],size[i],eff[i],y[c].mean(),y[~c].mean(),
                           (y[c]/total[c]).mean(),(y[~c]/total[~c]).mean()])
        for name,mask in [('all',s!=''),('without_short',~short),('coding',np.array(kinds)=='protein_coding'),
                          ('longest',np.isin(codes,['ENSMUST00000199708.4','ENSMUST00000053880.12']))]:
            for measure,vec in [('abundance',np.ones(len(s))),('effective',np.array(eff)),('length',np.array(size))]:
                b=a*vec[:,None]
                y=b[(s=='Grin2a')&mask].sum(0)/b[(s=='Grin2b')&mask].sum(0)
                assert np.all(y>0)
                r=[]
                for j in range(-1,len(y)):
                    keep=np.arange(len(y))!=j
                    r.append(2**(np.log2(y[~c&keep]).mean()-np.log2(y[c&keep]).mean()))
                u=b[short].sum(0)/b[s=='Grin2b'].sum(0)
                tables.append([study,name,measure,r[0],min(r[1:]),max(r[1:]),u[c].mean(),u[~c].mean()])
    dump(out/'form367.tsv','study transcript symbol class length effective ref_tpm mut_tpm ref_share mut_share',output)
    dump(out/'quotient367.tsv','study filter weight estimate omit_min omit_max short_share_ref_before_filter short_share_mut_before_filter',tables)
if __name__=='__main__':run(Path(sys.argv[1]))
