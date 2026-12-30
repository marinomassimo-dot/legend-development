"""Stress test for an interval with discordant time to *first* return.
python3 lag273.py > lag273.tsv  (requires the cycle 268 helper).
This does not reconstruct pairs. Equal recording weights, durations normalized
within event, equal population margins on synthetic common support only.
"""
from return268 import pairs, sided
from math import lcm

def bounds(a, b, t, pad):
    _,na,am,ase,ar=a
    _,nb,bm,bse,br=b
    if not pad:
        na,nb=ar,br
    # maximize number late for glia and minimize late for neurons
    alate = sided(am,ase,ar,t,-1)+na-ar
    blate = br-sided(bm,bse,br,t,1)
    common=lcm(na,nb)
    ga=alate*(common//na)
    ne=blate*(common//nb)
    # Minimum fraction late neurons with recovered astrocytes in any coupling
    # of these margins. Packing the late neurons with late glia first attains
    # this bound for the binary margins, not necessarily for full time data.
    floor=max(0,ne-ga)
    assert floor==sum((i<ne and i>=ga) for i in range(common))
    return [alate,na,blate,nb,floor,common,floor/common,floor/common/2]

def run():
    print('model','margin','time','glia_late_max','glia_n','neuron_late_min','neuron_n',
          'discordant_min','common_weight','conditional_lower_fraction','equal_margin_shift_to_erase_floor',sep='\t')
    for key,(a,b) in pairs.items():
        for pad in (False,True):
            for cut in (1.75,2.,2.25,2.5):
                print(key,'padded' if pad else 'observed',cut,*bounds(a,b,cut,pad),sep='\t')
    with open('co2_273.tsv','w',encoding='utf-8') as f:
        print('illustration_delta_pHi','CO2_ratio','HCO3_ratio_at_equilibrium',sep='\t',file=f)
        for dp in (-.10,-.05,0.,.05,.10):
            for q in (0.9,1,1.15,10**(-dp)):
                print(dp,q,q*10**dp,sep='\t',file=f)

if __name__=='__main__':run()
