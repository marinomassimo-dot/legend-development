"""ADV-546: rewrite the register text of six cards and remove internal clauses from two (usage: apply_register_edits.py <continuous_compounds/README.md>).

Only the text between a line's bold label and its first link is replaced; every link, and every other line, is kept byte for byte."""
import sys
from pathlib import Path

path = Path(sys.argv[1])
lines = path.read_text(encoding="utf-8").split("\n")

# (old bold label, new bold label, new text up to the first link)
SIX = [
    ("**Brivaracetam parked.**", "**Brivaracetam parked for pediatric WWOX trial priority.**",
     "No brivaracetam experiment exists in WWOX tissue: the WWOX recordings (mouse neocortex, PMID 34634460) did not include the drug, and the occupancy comparison is a calculation on "
     "adult healthy-volunteer imaging data. The study in primary rat astrocytes (PMID 35562864) reports that brivaracetam suppressed glutamate release evoked by an artificial "
     "high-frequency burst pattern, which does not measure absolute excitatory input. Direct firing measurements in cultured rat cortical and mouse CA1 neurons (PMID 25444522) "
     "found no reduction of sustained firing, which lowers priority for a firing correction inferred from a simulation (PMID 33916190). "
     "Reopen for matched absolute excitatory/inhibitory drug responses on relevant patterns or an interpretable WWOX-specific response."),
    ("**L-leucine parked for an unselected pediatric WWOX trial.**", "**L-leucine parked for an unselected pediatric WWOX trial.**",
     "In Aβ42-expressing fly heads, the mass-spectrometry peak assigned to leucine is 0.53 of the matched control after Wwox knockdown (five pools of ten heads per arm) and has no stable "
     "decrease in the LacZ background. In one differentiated human cell library per condition (public deposit GSE126075), the lower LARS1 transcript signal after WWOX knockdown is the "
     "same size as the shift of all genes, so a LARS1-specific effect cannot be separated. "
     "Reopen for joint free leucine, matched-ATP charging and labelled oxidative product in stage-matched WWOX neurons under controlled demand."),
    ("**L-ergothioneine parked for pediatric WWOX trial priority.**", "**L-ergothioneine parked for pediatric WWOX trial priority.**",
     "In healthy human volunteers given ergothioneine by mouth (PMID 27488221), total plasma and baseline-subtracted whole blood have different time courses. "
     "In mice fed an ergothioneine-free diet (PMID 38321007), restoring ergothioneine reversed the lower cognition and hippocampal neurogenesis, and a TrkB inhibitor blocked the recovery; "
     "this is the strongest in vivo TrkB comparator held and is not a WWOX preparation. "
     "Reopen for measured intact parent, genotype-selective mature neuronal output or evoked recovery, and preserved chloride-dependent inhibition."),
    ("**Sodium dichloroacetate parked.**", "**Sodium dichloroacetate parked.**",
     "No unselected pediatric WWOX trial is proposed now, and it is retained as a PDK comparator. A historical adolescent case directly measured DCA in CSF during oral accumulation. "
     "The randomized PDCD trial separated lower lactate from an inconclusive motor outcome. "
     "Reopen for WWOX-selective labelled oxidation and ATP recovery at measured attainable intracellular exposure. "
     "The one held WWOX-depleted human measurement of PDH activity (PMID 35328751, edited human fibroblasts) reports no significant difference between lines "
     "with no sample size or equivalence test, so it does not show unchanged activity; the neural transcripts do not support the premise of low "
     "neural PDC activity, which it does not refute either. "
     "Timed reopening on a PDHA1-phosphorylation or labelled-flux dataset in WWOX-deficient neural material, or a fresh search on 2026-12-28."),
    ("**Topiramate parked for an unselected trial.**", "**Topiramate parked for an unselected trial.**",
     "In mouse hippocampal nuclei, Grik1 was enriched in inhibitory nuclei and lower in WWOX knockout. An infant placebo-controlled trial (refractory partial-onset seizures, "
     "PMID 20089937) found no significant seizure effect and a fall in serum CO₂. In rat amygdala slices (PMID 19417176), a GluK1 agonist raised "
     "spontaneous and suppressed evoked inhibitory currents, and topiramate opposed both. One child with WWOX deficiency (PMID 39101447) had two roughly "
     "three-month intervals without recurrence on successive regimens, the second after topiramate was added, then spasms. "
     "Other exact-name case passages do not document an attributable withdrawal or rechallenge."),
    ("**Dimethyl fumarate.**", "**Dimethyl fumarate.**",
     "Retain as a conditional preclinical comparator; no pediatric WWOX trial priority is assigned now. In naïve mouse corticostriatal slices (PMID 25920452), directly applied monomethyl "
     "fumarate (MMF, the active metabolite) transiently reduces spontaneous excitatory frequency by about 20% (10 neurons, GABA-A transmission blocked; the percentage is read from a "
     "figure, the text gives P < 0.01). In rat cerebellar and hippocampal slice cultures after oxygen-glucose deprivation (PMID 39110748), the fitted half-maximal protective "
     "concentrations are several-fold higher. "
     "Reopen for verified local exposure with preserved inhibitory recruitment and a selective late energy or circuit benefit in matched WWOX tissue."),
]
done = []
for i, line in enumerate(lines):
    for old, new, body in SIX:
        if line.startswith(old + " ") and old not in done:
            tail = line[line.index(" [", len(old)):]
            lines[i] = new + " " + body + tail
            done.append(old)
assert len(done) == len(SIX), done

# Tideglusib: two internal clauses removed (the finding, its date and its search scope stay).
CUTS = [(" (internal decision note ADV-322)", ""), ("; the string list is in the internal ADV-214 record", "")]
for i, line in enumerate(lines):
    if line.startswith("**Tideglusib, completed targeted follow-up.**"):
        for old, new in CUTS:
            assert line.count(old) == 1, old
            line = line.replace(old, new)
        lines[i] = line
        break
else:
    raise SystemExit("tideglusib line not found")
path.write_text("\n".join(lines), encoding="utf-8")
print("edited", len(done), "cards and the tideglusib line")
