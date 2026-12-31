"""Bounding calculation for rat dialysate read visually and two in vitro binding assays."""
from tools_vt import *
def run():
    out=[]
    for a in (40,50,70,80):
        for r in (1.,.3082,.1929):
            c=a/432.5/r
            out.append((a,r,c,c/(2+c),c/(5.8+c),2/c,5.8/c,12/c))
    write('exposure','dialysate_ng_ml recovery assumed_uM occ_SPR occ_MST multiplier_SPR multiplier_MST multiplier_PC12',out)
if __name__=='__main__':run()
