"""Reciprocal one-base checks at the edges of a cassette. CLI CACHE OUT."""
import sys
from pathlib import Path
from coordinates import lift,bounds
from isoforms import emit

def run(b,out):
    d=b/'neural'
    a=bounds('chr3',10336129,10336300)
    p=lift(d,a,'hg38ToMm10')
    q=lift(d,p.values(),'mm10ToHg38')
    assert [p[i] for i in a]==list(bounds('chr6',113755217,113755388))
    assert all(q[p[i]]==i for i in a)
    emit(out/'pump_bounds.tsv','hg38_chr hg38_one_based mm10_chr mm10_one_based back_one_based',[(i[0],i[2],p[i][0],p[i][2],q[p[i]][2])for i in a])
if __name__=='__main__':run(*map(Path,sys.argv[1:]))
