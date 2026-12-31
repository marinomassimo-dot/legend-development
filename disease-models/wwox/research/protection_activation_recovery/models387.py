"""Public GRCm38.92 gene structures. GTF OUT. Terminal differences beyond the two long models."""
from chains386 import *
def main(gtf,out):
    seq=annotation(gtf)
    b=seq['ENSMUST00000177517']; a=seq['ENSMUST00000030170']
    rows=[]
    for t,v in sorted(seq.items()):
        if not (71615000<v[0][0]<71702000):continue
        bridge=junctions(v)
        z=any(c<=71633438 and d>=71633495 for c,d in v)
        n=sum(c<=71630562<d for c,d in v)
        rows.append([t,len(v),v[0][0],v[0][1],v[-1][1],int(z),n,int(junctions(a)[2]in bridge),int(all(i in bridge for i in junctions(b)[2:4])),int(any(abs(x-71630562)<=12 for x,y in v)),int(any(abs(x-71630535)<=12 for x,y in v))])
    dump(out/'models387.tsv','name exons tx_end last_exon_high tx_start covers57 covers_end skip includes starts_near_end starts_near_cluster',rows)
if __name__=='__main__':main(*map(Path,sys.argv[1:]))
