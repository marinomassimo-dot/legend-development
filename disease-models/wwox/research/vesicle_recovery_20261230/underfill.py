"""Model sensitivity on reported group means. No recorded events are imputed."""
import csv
# Platzer et al. PMID 36073542 Table 3. VGAT-null mouse striatal autapses with the indicated form.
# First charge pC, sucrose pC, mini amplitude pA, half width ms, mini frequency Hz,
# pvr, total train charge nC 10 and 40 Hz.
rows={
'WT':(79.13,652.2,25.18,11.19,1.31,0.111,1.19,1.05),
'A90T':(117.4,804,29.34,10.72,1.16,0.151,1.37,1.07),
'V263M':(36.32,333.9,17.53,10.45,0.92,0.104,0.60,0.53),
'L269P':(37.01,338.5,15.61,10.83,0.88,0.103,0.64,0.54),
'F322C':(31.54,306.3,15.55,10.27,0.52,0.108,0.35,0.29)}
with open('underfill.tsv','w') as stream:
    w=csv.writer(stream,delimiter='\t',lineterminator='\n')
    w.writerow('form first sucrose mini_amp width freq pvr ten forty forty_vs_first apparent_pool silent_fraction_need_amp silent_fraction_need_amp_width'.split())
    for name,row in rows.items():
        first,pool,amp,width,freq,pvr,ten,forty=[a/b for a,b in zip(row,rows['WT'])]
        # If both pools have same number of events and reference has none missing,
        # detectable events have charge ratio q and remaining events have zero charge,
        # then pool ratio = (1-missing)*q. Negative values are infeasible for this toy model.
        vals=[first,pool,amp,width,freq,pvr,ten,forty,forty/first,pool/amp,1-pool/amp,1-pool/(amp*width)]
        w.writerow([name]+[round(r,5) for r in vals])
