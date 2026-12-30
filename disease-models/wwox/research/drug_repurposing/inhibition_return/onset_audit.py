"""Check actual presynaptic onset against nominal delay and rate independently."""
from transfer import read,write,sys,np
rows=[]
for path,src in zip(sys.argv[1:],('primary','extension')):
    x,i,g,complete,direct,stable=read(path)
    error=(x[:,8,9]-x[:,7,9])*1000-i[:,10].astype(int)
    rate=1/(x[:,1,9]-x[:,0,9])
    badgap=abs(error)>5;badfreq=abs(rate-(50 if src=='primary' else i[:,14].astype(float)))>1
    for family in sorted(set(i[:,7])):
        for t,mask in [('complete',complete),('stable',stable)]:
            k=mask&(i[:,7]==family)
            rows.append([src,family,t,int(k.sum()),int((k&badgap).sum()),int((k&badfreq).sum()),
                         float(min(error[k])),float(max(error[k]))])
write('onset_audit','panel circuit selection sweeps gap_errors frequency_errors min_delay_error_ms max_delay_error_ms',rows)
