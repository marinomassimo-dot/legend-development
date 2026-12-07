# Domain by age band among held homozygous missense cases: prediction and rules, fixed before the class counts are computed (IT, 2026-12-07)

> Public, disease-level; reference genotype class only; hypothesis level; not medical advice. ADV approved the row (RP-061) and its wording rule on 2026-12-07.

Honest order of events: the 25-row case table of the F237L placement (`../f237l_placement_it55_20261207/RESULT.md`, kept outside git) had been built and read before this file was written. What had NOT been done: assigning regions, age bands or computing any count.

Question. Among held human homozygous missense alleles, do the ones with a case reported past childhood sit in a domain or residue class that the others do not?

Unit: the allele (one count per allele, however many rows it has). Alleles without a named residue are excluded. Alleles from reports with no nervous-system disease, or with no seizure disorder, are counted in a separate stratum and not in the main comparison.

Region rule (held statements only): WW region = residues 1 to 110 (the held construct statement gives ww 1-110 and ADH 110-414); SDR core = residues 121 to 330 (the repository's conventional range); residues 111-120 and 331-414 are named separately (linker; C-terminal tail). Where the source paper gives no domain, the repository range is used and the cell says so.

Age band: group A = at least one case of the allele reported at 15 years or older; group B = every reported case of the allele younger than 15 years. "Reported age" is the age at report or at the last examination stated in the held source, which is censoring by publication, not survival.

Prediction (probability about 0.7): the groups cannot be told apart by region in the held table. Reasons fixed in advance: Q230P, in the SDR core, already holds both early deaths and an adult survivor; most group B alleles are in infants at report, so the contrast is mostly age at report.

Wording rule for any null (ADV): "cannot be told apart in the held table (n small, report age is censored)". It must not read "no clustering". No class is claimed and none is excluded.

Refuting observations: (1) groups indistinguishable by region; (2) groups confounded by ascertainment (adults reported through ataxia or adult clinics, infants through epileptic-encephalopathy cohorts; report age is publication age); (3) about 4 group A alleles against about 3 group B alleles in the main stratum, with some domain assignments the repository's and not the paper's.

Output limit: region by band counts only, in git. The allele-level table pairs alleles with report ages and sits outside git (`/home/desktop/legend_it55_f237l/`), with sha256.
