"""Transparent manual figure reading, diagnostic bounds, no reconstructed individuals.
Coordinates in the PMC OA jpgs, screen y increases downward. Deliberately round ratios.
"""
from pathlib import Path
import hashlib,sys
from itertools import product
from fraction_tables import emit

root=Path(sys.argv[1])
keys={
'8097344-7.jpg':('PMC8097344.1/EMBR-22-e51851-g005.jpg','27bdedc41c02bbfc5a57d8bac56164c085e3d3ad69eb5872896ee59c4f7548ef'),
'7576594-4.jpg':('PMC7576594.1/41598_2020_73984_Fig4_HTML.jpg','152f98fd2a5b909ef2bdce3d5a81e614c9f2f531f645669345b86af184d648cc'),
'10823734-8.jpg':('PMC10823734.1/13024_2023_690_Fig8_HTML.jpg','b487af1d50ad5fcfe094ba4a23171cff2491f1fe5138664b6293cfd545478fdc')}
for f,(src,h) in keys.items():
    if not (root/f).is_file():
        import urllib.request
        (root/f).write_bytes(urllib.request.urlopen('https://pmc-oa-opendata.s3.amazonaws.com/'+src,timeout=60).read())
    assert hashlib.sha256((root/f).read_bytes()).hexdigest()==h

rows=[]
def compare(label,zero,yref,ytest,err):
    # Vary axis and both readings independently by the indicated pixels.
    def ratio(z,a,b):return (z-b)/(z-a)
    vals=[ratio(z,a,b) for z,a,b in product(*[(i-err,i+err)for i in [zero,yref,ytest]])]
    rows.append([label,zero,yref,ytest,err,*[round(x,3)for x in [ratio(zero,yref,ytest),min(vals),max(vals)]]])
# Figure 6G bars, integrated arbitrary fluorescence vs the corresponding WT.
for group,ref,y in [('Xrcc1',366,311),('Xrcc1_Parp1het',366,346),('Xrcc1_Parp1null',366,368),
                     ('Xrcc1_KU_vs_WT_KU',364,372),('Xrcc1_KU_vs_Xrcc1',311,372)]:
    compare(group,410,ref,y,2)
# Fig. 4B and D, facial nerve only
compare('POD7_WT_vs_baseline',363,278,329,4)
compare('POD7_Cd38null_vs_baseline',363,199,289,4)
compare('POD7_Cd38null_vs_WT',363,329,289,4)
compare('NR_vs_no_NR',858,744,658,4)
# Fig. 8 A3,B3,C3, KO plus SARM1 depletion vs KO control reagent
for group,zero,ref,y in [('DIV1_8',476,434,400),('DIV5_8',478,447,448),('DIV5_12',479,447,402)]:
    compare(group,zero,ref,y,3)
emit('train_checks','contrast axis_y reference_y test_y sensitivity_px estimate lower upper',rows)
# How small could the calcium response per initially present terminal be?
# Only an illustration. The number of all initially present sites was not reported.
emit('responders','relative_recruitment hypothetical_integrated_per_initial_site_vs_WT_KU',
     [(f,round(f*38/46,3)) for f in (0.5,0.75,1,1.25)])
