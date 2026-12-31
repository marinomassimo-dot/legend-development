"""Audit adjacent annotated singly charged fragments. Does not read unprovided raw spectra."""
from tools_vt import *
def run(d):
    # S7A, conventional neutral element masses in Da. A common proton and fragment series offsets cancel.
    c=12.;h=1.00782503223;o=15.99491461957;s=31.9720711744;n=14.00307400443
    sol=24*c+32*h+7*o
    cys=3*c+5*h+n+o+s
    rows=[]
    for group,series,left,right in [('left_control','b7_b8',826.52,1361.68),('right_exposure','b7_b8',826.66,1361.58),('left_control','y4_y5',487.29,1022.52),('right_exposure','y4_y5',487.47,1022.75)]:
        inc=right-left
        rows.append([group,series,left,right,inc,inc-cys,sol,inc-cys-sol])
    write('s7a','panel ions lower upper increment beyond_Cys SolA error_plus_SolA',rows)
    write('s7a_input','file sha256',[['mmc1.pdf',sha(d/'sola.pdf')]])
if __name__=='__main__':run(Path(sys.argv[1]))
