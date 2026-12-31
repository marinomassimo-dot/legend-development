"""Sensitivity of the reported amplitude comparison to the uncertainty label in Fig. 6A."""
from tools_vt import write
from slice_check import student_2
from math import hypot,sqrt
rows=[]
for assumption,div in [('SEM',1.),('SD',sqrt(15))]:
    t=(9.03-6.88)*div/hypot(1.23,.69)
    rows.append([assumption,15,9.03,6.88,1.23,.69,6.88/9.03,t,28,student_2(t,28)])
write('quantal_check','uncertainty n_per_group control_pA test_pA error_ctrl error_test abs_ratio t df two_sided',rows)
