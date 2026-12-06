"""ADV-565: arithmetic on group means printed in the primary papers (read from the PMC full text on 2026-12-06).
No test is run: the inputs are group means with n = cells; animals per group are not stated in the text read.
One uniform table on stdout (redirect to recompute_fractions.tsv). No concentration or dose appears here.
Kang rows: remaining_fraction = drug mean / control mean. Pothmann rows: the paper prints the percent reduction directly.
"""
H = ['study', 'drug', 'readout', 'cell_type', 'metric', 'value', 'ctrl_mean', 'drug_mean', 'unit', 'sem', 'n_cells_ctrl', 'n_cells_drug', 'locator']
rows = []
kang = [
    ('persistent Na current peak (TTX-subtracted ramp)', 'PV basket cell (PV-Cre x Ai9, tdTomato+, biocytin morphology)', 175.0, 39.3, 'pA', 6, 6, 'Results, Fig. 6E'),
    ('persistent Na current peak (TTX-subtracted ramp)', 'CA1 pyramidal (location and morphology)', 176.3, 62.4, 'pA', 6, 5, 'Results, Fig. 8D'),
    ('firing rate, 1 s step at +700 pA', 'PV basket cell', 149.0, 5.1, 'Hz', 6, 6, 'Results, Fig. 7B'),
    ('firing rate, 1 s step at +700 pA', 'CA1 pyramidal', 37.0, 15.7, 'Hz', 6, 9, 'Results, Fig. 9B'),
]
for r, c, a, b, u, na, nb, loc in kang:
    rows.append(['Kang 2020 PMID 31550457', 'phenytoin', r, c, 'remaining_fraction', f'{b / a:.3f}', a, b, u, '', na, nb, loc])
poth = [('CA1 pyramidal', 20.1, 2.3, 9), ('basket cell (post hoc morphology)', 23.6, 7.6, 7), ('OLM interneuron', 27.2, 6.7, 7), ('proximal-dendrite-targeting interneuron', 55.2, 7.6, 7)]
for c, m, e, n in poth:
    rows.append(['Pothmann 2014 PMID 25031410', 'carbamazepine', 'maximal firing rate, 1 s current injection', c, 'percent_reduction', m, '', '', 'percent', e, n, n, 'Results, Figs. 1D, 2B, 3'])
rows.append(['derived', 'carbamazepine', 'basket cell minus pyramidal, reduction', 'difference', 'percentage_points', round(23.6 - 20.1, 1), '', '', 'points', '', '', '', 'paper reports post hoc differences only for the proximal-dendrite class versus the other three'])
print('\t'.join(H))
for r in rows:
    print('\t'.join(str(x) for x in r))
