#!/usr/bin/env python3
"""ADV-404: apply the v1.1 corrections to the ADV-401 map after the second blind reading.
Usage: python3 -I apply_v11_fixes.py <map_in.md> <map_out.md>
Every replacement must match exactly once (else the script stops). Prints the id of each applied fix."""
import sys

src, dst = sys.argv[1:3]
t = open(src, encoding='utf-8').read()

FIXES = [
 ('V0', '# Outcome-to-decision map for the three decisive measurements (ADV-401, SCI, 2026-12-03)',
  '# Outcome-to-decision map for the three decisive measurements (ADV-401, SCI, 2026-12-03; v1.1 ADV-404, 2026-12-03)\n\n> **v1.1 (ADV-404, 2026-12-03).** A second blind reader (one delegate) read this map against the cited lines as they stand now, and the briefs moved after the map was frozen (ADV-399, ADV-400). Cells changed by that reading are marked **[v1.1]** and listed with their reason in section 7.1; the new cases (the partial branch of the AMPAR arm, the ADV-399 cases, section 15 of the RNA brief) are in sections 2b and 7.2 to 7.4; one-page summary: `SUMMARY_ONE_PAGE_ADV404.md`. Version 1.0 is kept unchanged in `adv404_map_second_reader_sci_20261203/MAP_AS_GIVEN_TO_THE_SECOND_READER.md`.'),
 ('F-intro', 'N in one host only is "host-dependent" and releases nothing [E:B391].',
  'NORMAL in one host and anything else in the other is "host-dependent" and releases nothing [E:B391]; a difference between the two constructs (M1, M2\') in one host is "construct-dependent" and releases nothing, and release needs NORMAL for every construct run in both hosts [E:B400] [v1.1].'),
 ('F01', 'P1 becomes MEASURED in that host only; it releases the protein follow-on only if NORMAL in both hosts with all controls passed;',
  'P1 would become MEASURED normal in that host only (inference [v1.1]); the protein follow-on is released only if NORMAL for every construct run (M1 and M2\' called separately) in both hosts with all controls passed [E:B391,B400];'),
 ('F-Nearliest', '[N] after three preparations in two hosts (ADV-391 14.1 items 4 and 5); six if UNDECIDED',
  '[P:B391,B400] three independent preparations per construct and host (ADV-391 14.1 item 4); the core plate is 13 constructs, so 78 independent preparations in two hosts (RNA brief 15.2); the extension to six is made only after exactly one positive of three, and two positives of six stay UNDECIDED (15.1 item 5), so "six if UNDECIDED" does not guarantee a call [v1.1]'),
 ('F02', 'an endogenous-allele arm for the NMD question (ADV-380: the minigene cannot test it, endogenous arm unconfirmed); the RP-037 G137E cell decision (ADV-372 left it ABSENT)',
  'the RP-037 G137E cell decision (ADV-372 left it ABSENT); [N] an endogenous-allele arm for the NMD question (ADV-380 states only the limit "minigene cannot test it; endogenous arm unconfirmed" and proposes no arm) [v1.1]'),
 ('F03', "which ADV-381's definition would score as V, not O",
  "ADV-381 scores V only if the wild type gives no normal band (F1c), so a wild type with a normal band plus products of its own falls in no category of the sheet [v1.1]; the brief's own reading is now graded: a wild-type f of 0.10 or more, or a floor L above 0.10, blocks a NORMAL release while ABERRANT calls remain possible (15.1 item 2) [E:B400]"),
 ('F04', 'R1 S, C or O: RP-015',
  'R1 S or C (O only once its product is read from sequence as null-like or an unpredicted frame change: T372 section 2, the aberrant rows) [v1.1]: RP-015'),
 ('F05', 'one of the three falsifications listed for rank 2 (ADV-355) is not met',
  'two of the three falsifications listed for rank 2 (ADV-355) are not met (cell-type structure against "similar across cell types"; an extra reduction under the NAM against "no extra reduction"); the third, reduced early inhibitory recruitment, is read separately in the same slices (brief section 3, cross-cutting) [v1.1]'),
 ('F06', 'P3 stays CONSTRUCTED',
  'P3 receives a native number in this line as under A, B and C; only the pattern label is absent [v1.1]'),
 ('F16', 'R2 A or B: the label of P3 (CONSTRUCTED to a number in this line, pyramidal cells only)',
  'R2 A, B, C or X (any readable panel): the label of P3 (CONSTRUCTED to a number in this line, per cell type) [v1.1]; for R2 A or B,'),
 ('F09', 'RP-054 resume condition (a pre-onset preparation or OPC counts) met for that readout;',
  "RP-054's resume text names an operator-supplied per-animal myelin datum, a Wwox-null pup preparation, or a held paper with OPC stage counts in Wwox-null brain before onset: a Stage 1 result comes from the conditional, neuron-targeted cross (the null is Stage 2, optional), so it is not the second or third; whether it meets the first is ADV's reading (inference) [v1.1];"),
 ('F20', 'P8 if the neuron-normalised sterol marker passes;',
  'P8: a passing neuron-normalised sterol marker shows that a difference exists, not that a sterol fall limits myelination (B390 section 10) [v1.1];'),
 ('F10', '[E:A395] close design questions',
  '[P:A395] design questions'),
 ('F10b', 'numerical reading of the block table)',
  'numerical reading of the block table) are conditions for starting the first harvest (ADV-395), not a response to this outcome; [N] after UNINFORMATIVE the first check is which clause failed (deletion completeness, a positive control, fewer than 5 pairs, an event before sampling, A3 without a deficit) [v1.1]'),
 ('F12a', 'a pre-onset difference in the null says',
  'a pre-onset difference in the line run (Stage 1 is the conditional, neuron-targeted cross; the null is Stage 2, optional: B390 section 3) says'),
 ('F12b', 'PRESENT sterol readout in the null may',
  'PRESENT sterol readout in the line run may'),
 ('F14', 'it closes the G137E protein arms and the AMPAR route together',
  'if skipping is complete it closes the G137E protein arms and the AMPAR route together, if partial they narrow [v1.1]'),
 ('F15', 'reported as host-dependent [E:B391]',
  'reported as such [E:B391] ("host-dependent" is the label of 14.1 item 5 for NORMAL in one host and anything else in the other) [v1.1]'),
 ('F17', 'The soticlestat line',
  'The sterol-pathway compound line'),
 ('F18', 'RP-059 answered on its GluN2A side',
  'RP-059 (resume text: a subunit-resolved pharmacology of the slice bursts) is met only in part by native fractions, the burst arms carry the pharmacology (inference) [v1.1]'),
 ('F19', '[E:F2f] pyramidal fraction at or above 40',
  '[P:F2f] pyramidal fraction at or above 40 (the sheet\'s event is the wider one, whatever the PV and SST cells show; B also needs all three at 40 and pairwise differences below 15) [v1.1]'),
 ('F-yield', 'at the published yield (1.75',
  'at the published number (ADV-380: slices analysed per mouse, not shown to be a yield) (1.75'),
 ('F-RP059X', 'RP-059 stays waiting',
  'RP-059 stays waiting (its resume text asks for subunit-resolved pharmacology of the bursts, which fractions without a pattern do not supply) [v1.1]'),
 ('F07', 'prior 0.3 for partial persistence',
  'prior 0.3 is ADV-382 decision 1\'s directional bin "persist partly", not the at-most-10-percent zone: see 2b [v1.1]'),
 ('F-N-E2', 'G137E has a protein, while',
  'with NORMAL in both hosts and both constructs (otherwise nothing is released) G137E has a protein, while'),
 ('F-S53a', 'R1 N in both hosts: the RP-057',
  'R1 N in both hosts and both constructs: the RP-057'),
 ('F-S53b', 'becomes active',
  'should carry the phrase (ADV-365 line 108 proposes it; ADV decides) [v1.1]'),
 ('F-A-oxy', 'loses its subunit route only if',
  'needs a sterol difference that persists to P13 to P17, and R2 A says the GluN2B-NAM-sensitive fraction is low at that age; the link loses its subunit route only if'),
 ('F-RP055', 'RP-055 keeps its G137E half', 'RP-055: G137E enters the question (T372 section 2) [v1.1]'),
 ('F-Cearl', 'without it C may read as N (inference)', 'without it the run cannot release NORMAL (15.1 item 7: the 2-nt area is added to the normal peak and the Sanger trace of the band is reported) [E:B400], while the sheet could still score such a C as N (inference) [v1.1]'),
 ('F-UNDEC', 'three more preparations, then a call [E:B391]', 'three more preparations, then a call; two positives of six stay UNDECIDED and release nothing [E:B391,B400] [v1.1]'),
 ('F11', 'the arm follows the 5-pair rule',
  'the arm follows the 5-pair rule (the sheet scores a seizure in any sampled animal before the sampling age as UNINFORMATIVE, F3c, while the brief moves that animal and continues if five pairs remain: the sheet governs scoring, the brief governs the run) [v1.1]'),
]

for fid, old, new in FIXES:
    n = t.count(old)
    if n != 1:
        sys.exit('FIX %s: anchor found %d times' % (fid, n))
    t = t.replace(old, new)
    print('applied', fid)
open(dst, 'w', encoding='utf-8').write(t)
print(len(FIXES), 'replacements')
