"""Public Allen mouse experiment, aggregate replay. Compare per-mouse fractions."""
from pathlib import Path
import numpy as np,sys,csv
def main(data,out):
 d={}
 for r in csv.DictReader(open(data/'vb_hits382.tsv'),delimiter='\t'):
    k=int(r['index']),r['block'],r['waveform'],int(r['relative']),int(r['ms']),int(r['end'])
    assert k not in d
    d[k]=np.array([int(r[x])for x in 'real_hits omitted_hits real_spikes omitted_spikes'.split()])/int(r['opportunities'])
 z=[]
 for group in ['all','short','long']:
    for pos in [-1,0,1,2]:
        for w in [(40,120),(120,200),(200,280),(280,360),(0,40),(0,200)]:
            for tag in ['prob','count']:
                if tag=='prob' and w[1]-w[0]!=80:continue
                for block in ['active','replay','active-replay']:
                    both=[]
                    for b in ['active','replay']:
                        full=[]
                        for i in range(1,18):
                            if (i,b,group,pos,*w)not in d:continue
                            f=lambda t:d[(i,b,group,pos,*t)][slice(0,2) if tag=='prob'else slice(2,4)]
                            r,o=f(w);k=(w[1]-w[0])/80
                            u,v=f((-80,0))*k;u2,v2=f((-240,-160))*k
                            full.append([r,o,r-o,r-u,o-v,r-u-o+v,r-u2-o+v2])
                        both.append(np.asarray(full))
                    y={'active':both[0],'replay':both[1],'active-replay':both[0]-both[1]}[block]
                    if not len(y):continue
                    z.append([group,pos,*w,tag,block,len(y),*np.round(y.mean(0),7),*np.round(np.median(y,axis=0)[[2,5,6]],7),*np.sum(y[:,[2,5,6]]>0,axis=0)])
 with open(out/'vb_compare382.tsv','w')as f:
    wr=csv.writer(f,delimiter='\t',lineterminator='\n');wr.writerow('waveform pos ms end metric block mice reference omission difference ref_vs_pre omission_vs_pre adjusted adjusted2 raw_median adj_median adj2_median positive adj_positive adj2_positive'.split());wr.writerows(z)
if __name__=='__main__':main(*map(Path,sys.argv[1:]))
