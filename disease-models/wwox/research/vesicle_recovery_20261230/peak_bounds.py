"""Nonpaired optical sensitivity. Execute as python3 -B peak_bounds.py workbook.
Importing bms intentionally reruns all workbook checks and tables."""
from bms import a,series,row,c,np,write
def pairbounds(x,y):
    # Rearrangement inequality over any bijection of the two supplied marginals.
    s,t=np.sort(x),np.sort(y)
    return [s@t[::-1]/len(x),x.mean()*y.mean(),s@t/len(x)]
t=series(a,'B',69,48)
z=np.array([row(a,i,3,65) for i in range(69,117)])
w=write('peak_bounds','source n metric mean leave_min leave_max paired_min product_of_means paired_max')
k=0
for h,n in zip('AV AW AX AY'.split(),[19,15,16,15]):
    peak=series(a,h,5,n)
    block=z[:,k:k+n]
    k+=n
    init=block[t==52][0]
    for end in [76,100,124,168,188]:
        y=block[t==end][0]
        q=(t>=52)&(t<=end)
        for label,metric in [('fall',init-y),('fall_floor0',init-np.maximum(y,0)),('area',np.trapezoid(block[q],t[q],axis=0)/(end-52))]:
            om=(metric.sum()-metric)/(n-1)
            w([h,n,label+str(end),*np.round([metric.mean(),om.min(),om.max(),*pairbounds(metric,peak)],6)])
d=c(14)
w=write('counter','panel source n mean median')
for tag in ['AE','AF','AG','AH']:
    y=np.array([d[tag+str(r)] for r in range(16,24) if tag+str(r) in d])
    w(['S6a_iii',tag,len(y),*np.round([y.mean(),np.median(y)],6)])
