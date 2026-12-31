"""Normal developmental processed assigned transcript matrix only. Same family as long_forms."""
from long_forms import *
import numpy as np,csv,re
from choices import out
from collections import defaultdict
def main(d):
    for fname in ['model195.sha256','long195.sha256']:
        for line in (out.parent/'protection_activation_recovery'/fname).read_text().splitlines():
            h,f=line.split();assert hashlib.sha256((d/f).read_bytes()).hexdigest()==h
    mapping={r['transcript']:('A' if r['cds_nt']=='2880'else 'B' if r['cds_nt']=='2532' else 'Ju' if r['transcript']=='ENSMUST00000174456.7'else 'Ji' if r['transcript']=='ENSMUST00000172789.1'else 'other')for r in rows('GB_paths.tsv')if r['ref']=='GRCm38.92'}
    target='ENSMUSG00000024462.17'
    names={}
    with gzip.open(d/'gencode.vM21.annotation.gtf.gz','rt') as f:
        for l in f:
            if target not in l or '\ttranscript\t' not in l:continue
            attr=dict(re.findall(r'(\w+) "([^"]+)"',l.split('\t')[-1]))
            names[attr['transcript_name']]=attr['transcript_id']
    with gzip.open(d/'barcodes.tsv.gz','rt')as f:bar=[l.strip().split('::')for l in f]
    with gzip.open(d/'features.tsv.gz','rt')as f:feat=list(csv.reader(f,delimiter='\t'))
    keep={str(i):row[1]for i,row in enumerate(feat,1) if row[0]==target}
    mat={k:np.zeros(len(bar))for k in keep.values()}
    assert len(keep)==len(mat)
    with gzip.open(d/'matrix.mtx.gz','rt')as f:
        a,b,c=map(int,next(l for l in f if not l.startswith('%')).split())
        assert (a,b)==(len(feat),len(bar))
        for n,l in enumerate(f,1):
            j,_,rest=l.partition(' ')
            if j in keep:
                i,z=rest.split()
                mat[keep[j]][int(i)-1]+=float(z)
        assert c==n
    data=[];res=[];summary=[]
    measure=defaultdict(lambda:np.zeros(len(bar)))
    for n,val in sorted(mat.items()):
        ident=names.get(n,'NA')
        tag=mapping.get(ident,'other' if ident!='NA'else 'unknown')
        measure[tag]+=val
        data.append([n,ident,tag,val.sum()])
    def info(idx):
        u,v,w,x,y,z=[measure[j][idx].sum() for j in ('A','B','Ju','Ji','other','unknown')]
        return [u,v,w,x,y,z,(w+x)/u if u else 'NA',w/(w+x)if w+x else 'NA',u/v if v else 'NA']
    for region in ('Hippocampus','VisCortex'):
        for age in ['P14','P21','P28','P56']:
            for typ in ['all','ExciteNeuron','InhibNeuron','Astro']:
                loc=[i for i,l in enumerate(bar)if l[0]==age and l[2]==region and (l[4]==typ or typ=='all')]
                if not loc:continue
                for m in sorted(set(bar[i][1]for i in loc)):
                    sel=[i for i in loc if bar[i][1]==m]
                    res.append([region,age,m,typ,len(sel),*info(sel)])
                summary.append([region,age,typ,len(loc),*info(loc)])
    save('GB_mapping.tsv','label reference model weight',data)
    head=' bins A B Ju Ji other unknown J_A upstream_share A_B'
    save('GB_labels.tsv','region age label class'+head,res)
    save('GB_classes.tsv','region age class'+head,summary)
if __name__=='__main__':main(Path(sys.argv[1]))
