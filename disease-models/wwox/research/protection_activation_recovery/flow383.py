"""Public mouse N33. Keep eligible commands in the 24 labels whether or not a spike followed. SYN OUT."""
from offset383 import *
def main(folder,out):
    base=make(folder)
    allrows=collections.defaultdict(list)
    for v,x,y in read(folder,1,100):
        if v['arm']==1 and v['gap']in GAPS and v['idx'] in base:
            allrows[v['idx'],v['gap']].append(v)
    def rates(v):
        clean=v['train'];probe=v['probe'];no_target=not v['target']
        eligible=no_target and -65<=v['ref']<=-45
        return [1,clean,probe,clean*probe,v['target'],v['extra']>0,eligible,eligible*clean*probe]
    z=[]
    for gap in GAPS:
        totals=np.array([np.sum([rates(v)for v in allrows[i,gap]],0)for i in base])
        assert totals.shape==(24,8)
        f=totals.sum(0)
        z.append([gap,len(totals),*f,sum(len(y[GAPS.index(gap)]) for y in base.values()),*(totals[:,1:4]/totals[:,[0]]).mean(0)])
    dump(out,'flow383.tsv','gap labels raw train_ok probe_ok both_ok target_spike extra eligible both_eligible compared avg_train avg_probe avg_both',z)
if __name__=='__main__':main(*map(Path,sys.argv[1:]))
