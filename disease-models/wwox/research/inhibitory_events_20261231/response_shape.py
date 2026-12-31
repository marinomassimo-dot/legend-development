"""Dimensionless sensitivity only. Table 2, PMID 12235271. Relative to own baseline."""
from ordinals import save
from math import isclose
def frac(x,h):
    return x**h/(1+x**h)
def main():
    m=72/40
    cross=m**(1.5/(1.5-1.1))
    records=[]
    for x in [.1,.25,.5,1,2,4,8,cross,16]:
        w=frac(x,1.1)
        for label,h in [('same',1.1),('fit',1.5)]:
            v=frac(x/m,h)
            ratio=m*x**(1.1/h-1)
            assert isclose(frac(x*ratio/m,h),w)
            assert label!='same' or v<w
            if label=='fit' and x==cross:assert isclose(w,v)
            records.append([label,x,w,v,100*(v-w),100*(.8*v-w),ratio,w/v])
    save('response_shape.tsv','slopes effective_WT WT_fraction altered_fraction diff_pp diff_80pct_max_pp ligand_ratio_for_equal max_ratio_for_equal',records)
if __name__=='__main__':main()
