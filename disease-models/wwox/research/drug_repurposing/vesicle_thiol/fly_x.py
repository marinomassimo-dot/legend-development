"""X-linked background and read ambiguity controls, separate datasets E-MTAB-14948/14949."""
from tools_vt import *
import re,gzip,numpy as np
from identity import fasta
from collections import defaultdict

def run(d):
    fn=next(d.glob('Drosophila*.gtf.gz'))
    genome=next(d.glob('Drosophila*.dna.toplevel.fa.gz'))
    meta={};exons=defaultdict(list);cds=defaultdict(list)
    with gzip.open(fn,'rt')as f:
        for line in f:
            if line.startswith('#'):continue
            u=line.split('\t')
            if u[2] not in ('gene','exon','CDS'):continue
            if 'gene_biotype "protein_coding"' not in line:continue
            if u[2]!='gene' and 'gene_name "Gss' not in line:continue
            keys=dict(re.findall('([a-z_]+) "([^"]+)"',line))
            g=keys.get('gene_name',keys['gene_id'])
            i,j=int(u[3])-1,int(u[4])
            if u[2]=='gene':meta[keys['gene_id']]=(g,u[0],(i+j)//2)
            elif g in ['Gss1','Gss2']:
                assert u[0]=='X' and u[6]=='+'
                (exons if u[2]=='exon' else cds)[g,keys['transcript_id']].append((i,j))
    seq=next(x.upper()for name,x in fasta(genome)if name.split()[0]=='X')
    rows=[]
    for typ,part in [('full',exons),('CDS',cds)]:
        path={k:''.join(seq[i:j] for i,j in sorted(v))for k,v in part.items()}
        for (g,t),s in sorted(path.items()):
            for w in [36,50,75,100,150]:
                alt={r[p:p+w]for (gene,_),r in path.items() if gene!=g for p in range(len(r)-w+1)}
                assert alt
                safe=[s[p:p+w]not in alt for p in range(len(s)-w+1)]
                rows.append([typ,g,t,len(s),w,len(safe),sum(safe),sum(safe)/len(safe)])
    write('fly_ambiguity','region gene transcript bases word windows absent_other fraction',rows)
    write('fly_reference','source sha256',[(p.name,sha(p))for p in (fn,genome)])
    # Reconstruct integer matrix in the order of the labelled sample units. Verify sentinels.
    mat=[];names=[];size=[]
    for row in tsv('fly_head_units.tsv'):
        n=row['unit']
        file,=(d/'fly').glob(n+'_*.featurecount')
        with file.open()as f:
            assert '"-M"' not in next(f)
            next(f)
            counts={s.split('\t',1)[0]:int(s.rsplit('\t',1)[-1])for s in f}
        assert sum(counts.values())==int(row['assigned'])
        if not mat:
            ids=[i for i in counts if i in meta]
            genes,chrom,coord=(np.array(q)for q in zip(*[meta[i]for i in ids]))
        v=np.array([counts[i]for i in ids])
        for g in ('Gss1','Gss2','Zw','Pgd','Wwox','Trx-2','Gclc'):assert v[genes==g].item()==int(row[g])
        mat.append(v);names.append(n[0]);size.append(float(row['size']))
    mat=np.array(mat)
    sel=np.array(names)
    ref=['Zw','Pgd','Gclc','Trx-2','Wwox']
    rows=[];ext=[];pairs=[]
    for mode,codes in [('KD','FGHI'),('gain','JKLM')]:
        sub=np.isin(sel,list(codes))
        v=np.flatnonzero(sub)
        keep=np.all(mat[v]>0,axis=0)
        log=np.log2(np.maximum(mat,1)/np.array(size)[:,None])
        dx,dy=[log[sel==s].mean(0)-log[sel==c].mean(0) for s,c in zip(codes[::2],codes[1::2])]
        expression=log[v].mean(0)
        excluded=np.isin(genes,ref)
        for tag in ref:
            k,=np.flatnonzero(genes==tag)
            assert keep[k]
            for label,check in [('all',keep),('chrom',chrom==chrom[k]),('expression',abs(expression-expression[k])<=1),
               ('both',(chrom==chrom[k])&(abs(expression-expression[k])<=1)),('local',(chrom==chrom[k])&(abs(coord-coord[k])<=500000))]:
                j=np.flatnonzero(keep&check&~excluded)
                extreme=(np.minimum(dx,dy)>=min(dx[k],dy[k])) if dx[k]>0 else (np.maximum(dx,dy)<=max(dx[k],dy[k]))
                rows.append([mode,tag,chrom[k],label,len(j),2**dx[k],2**dy[k],2**np.median(dx[j]),2**np.median(dy[j]),int(sum(extreme[j])) if dx[k]*dy[k]>0 else None])
                if label=='both':
                    ordering=sorted(j,key=lambda a:(max(dx[a],dy[a]),genes[a]))
                    for z in ordering[:5]:ext.append([mode,tag,genes[z],coord[z],2**dx[z],2**dy[z]])
        a,b=[np.flatnonzero(genes==g).item() for g in ['Zw','Pgd']]
        for width in [.5,1,2]:
            i,j=[np.flatnonzero(keep&(chrom=='X')&(abs(expression-expression[k])<=width)&~excluded) for k in (a,b)]
            # Ordered distinct replacements, one matched to each role. Require both means lower in both backgrounds.
            allowed=i[:,None]!=j[None,:]
            each=(dx<0)&(dy<0)
            score=np.maximum(dx,dy)
            min_pair=np.maximum(score[i,None],score[None,j])
            near=((score[i,None]<=score[a])&(score[None,j]<=score[b]))
            pairs.append([mode,width,len(i),len(j),allowed.sum(),(allowed&each[i,None]&each[None,j]).sum(),
                 (allowed&(min_pair<=max(score[a],score[b]))).sum(),(allowed&near).sum()])
    write('fly_x','mode target chr reference n LacZ AB42 median_LacZ median_AB42 at_least_weaker',rows)
    write('fly_x_others','mode target competitor midpoint LacZ AB42',ext)
    write('fly_x_pairs','mode width Zw_controls Pgd_controls pairs both_negative both_at_least_weaker each_at_least_own',pairs)
if __name__=='__main__':run(Path(sys.argv[1]))
