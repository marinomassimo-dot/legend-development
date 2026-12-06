"""ADV-565: arithmetic on group means printed in the primary papers (read from the PMC full text on 2026-12-06).
No test is run: the inputs are group means with n = cells; animals per group are not stated in the text read.
Output: recompute_fractions.tsv (stdout). No concentration or dose appears here.
"""
rows = [
    # study, readout, cell type, control mean, drug mean, unit, n_ctrl, n_drug, locator
    ('Kang 2020 PMID 31550457', 'persistent Na current peak (TTX-subtracted ramp)', 'PV basket cell (PV-Cre x Ai9, tdTomato+, biocytin morphology)', 175.0, 39.3, 'pA', 6, 6, 'Results, Fig. 6E'),
    ('Kang 2020 PMID 31550457', 'persistent Na current peak (TTX-subtracted ramp)', 'CA1 pyramidal (location and morphology)', 176.3, 62.4, 'pA', 6, 5, 'Results, Fig. 8D'),
    ('Kang 2020 PMID 31550457', 'firing rate, 1 s step at +700 pA', 'PV basket cell', 149.0, 5.1, 'Hz', 6, 6, 'Results, Fig. 7B'),
    ('Kang 2020 PMID 31550457', 'firing rate, 1 s step at +700 pA', 'CA1 pyramidal', 37.0, 15.7, 'Hz', 6, 9, 'Results, Fig. 9B'),
]
print('study\treadout\tcell_type\tctrl_mean\tdrug_mean\tunit\tn_ctrl_cells\tn_drug_cells\tremaining_fraction\tlocator')
for s, r, c, a, b, u, na, nb, loc in rows:
    print(f'{s}\t{r}\t{c}\t{a}\t{b}\t{u}\t{na}\t{nb}\t{b / a:.3f}\t{loc}')
# Pothmann 2014 PMID 25031410: reductions are printed as percent of control maximal firing rate (1 s current injection), mean +- SEM
poth = [('CA1 pyramidal', 20.1, 2.3, 9), ('basket cell (post hoc morphology)', 23.6, 7.6, 7), ('OLM interneuron', 27.2, 6.7, 7), ('proximal-dendrite-targeting interneuron', 55.2, 7.6, 7)]
print()
print('study\treadout\tcell_type\treduction_percent\tSEM\tn_cells\tdrug\tlocator')
for c, m, e, n in poth:
    print(f'Pothmann 2014 PMID 25031410\tmaximal firing rate, 1 s current injection\t{c}\t{m}\t{e}\t{n}\tcarbamazepine\tResults, Figs. 1D, 2B, 3')
print('# difference basket cell minus pyramidal (percentage points):', round(23.6 - 20.1, 1), '; the paper reports post hoc differences only for the proximal-dendrite class versus the other three.')
