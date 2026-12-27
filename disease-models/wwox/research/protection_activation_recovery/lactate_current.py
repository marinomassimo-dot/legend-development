"""Direct group comparison of normalized firing from public eLife Fig. 5D/E data."""
from pathlib import Path
import numpy as np
import sys, hashlib, itertools, xlrd
from urllib.request import urlopen


def read(directory, n, digest):
    filename=f"elife-71424-fig5-data{n}.xls"
    p=directory/filename
    if not p.exists():
        p.write_bytes(urlopen("https://pmc-oa-opendata.s3.amazonaws.com/PMC8651295.1/"+filename, timeout=60).read())
    assert hashlib.sha256(p.read_bytes()).hexdigest()==digest
    return xlrd.open_workbook(p).sheet_by_index(0)


def run(directory):
    directory.mkdir(exist_ok=True,parents=True)
    d=read(directory,3,"152ec77b1622e81a7f679978e8972a9d495208642dfda7a7a435ddf4bbea45fe")
    e=read(directory,4,"c0c68877e37cc4db9ad5a288675bbd1af76982de762ab6d7dd7e54d1f56fd343")
    a=np.array([row[2:5] for row in (d.row_values(i) for i in range(1,12)) if row[4]!=''])
    assert len(a)==10
    print("Fig5D complete cells"," ".join(f"{z:.6f}" for z in a.mean(0)))
    print("D below L in all paired cells",sum(d.cell_value(i,3)<d.cell_value(i,2) for i in range(1,12)),11)
    print("T above D",sum(a[:,2]>a[:,1]),len(a))
    labels=np.array(e.col_values(1,1,20))
    x=np.array(e.col_values(3,1,20))
    wt=labels=="WT"
    assert wt.sum()==9 and (labels=="Kcnj11 KO").sum()==10
    groups=np.array(list(itertools.combinations(range(len(x)),wt.sum())))
    mask=np.zeros((len(groups),len(x)),bool)
    mask[np.arange(len(groups))[:,None],groups]=True
    for name,y in [('ratio',x),('log2',np.log2(x)),('rank',x.argsort().argsort()+1)]:
        assert len(np.unique(y))==len(x)
        delta=lambda a,b:a.mean()-b.mean()
        obs=delta(y[wt],y[~wt])
        alt=(mask@y)/wt.sum()-((~mask)@y)/(~wt).sum()
        tail=np.count_nonzero(abs(alt)>=abs(obs)-1e-10)
        loo=[delta(y[wt&(np.arange(len(x))!=i)],y[(~wt)&(np.arange(len(x))!=i)]) for i in range(len(x))]
        print(name,"WT KO means, difference, omission range, absolute permutation tail, assignments, fraction",*(round(float(z),6) for z in (y[wt].mean(),y[~wt].mean(),obs,min(loo),max(loo),tail,len(groups),tail/len(groups))))
    print("medians",np.median(x[wt]),np.median(x[~wt]))


if __name__=="__main__":
    run(Path(sys.argv[1]))
