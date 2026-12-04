"""ADV-422: verify every quoted brief line verbatim and the absence greps.
usage: check_quotes_and_absences.py MYELIN_BRIEF PUP_BRIEF"""
import sys, re
m = open(sys.argv[1], encoding="utf-8").read()
p = open(sys.argv[2], encoding="utf-8").read()
norm = lambda s: s.replace("**", "").replace("*", "")
m, p = norm(m), norm(p)
Q = {
"M1": (m, "healthy (wild-type) mouse pups"),
"M2": (m, "work in a disease model, choose an amount, or study any mutant"),
"M3": (m, "perfusion-fixed brain, laboratory's method"),
"M4": (m, "layer 4 of the somatosensory cortex (primary), and the midline corpus callosum (secondary"),
"M5": (m, "a satellite group never used for tissue (surgery contaminates tissue markers)"),
"M6": (m, "a stated, identical time from the last handling to the perfusion in every animal"),
"M7": (m, "weight at the start of exposure and at harvest"),
"M8": (m, "identical handling in all arms including vehicle"),
"M9": (m, "Stage 3, a Wwox mutant line against wild-type littermates, three arms, two ages"),
"M10": (m, "The line, its onset age and its seizure monitoring are given by the order sheet of that stage"),
"M11": (m, "it is an age at which a healthy wild-type mouse has no seizure to confound the readout"),
"M12": (m, "a functional myelin readout (no sheath, conduction or behaviour is measured)"),
"M13": (m, "the comparator is not a placebo, it is the control for \"any drug that lowers activity\""),
"P1": (p, "(a drop of trunk blood at the moment of decapitation, same method in all animals)"),
"P2": (p, "Weight, glucose and milk-spot are required covariates"),
"P3": (p, "no value exists below P10"),
"P4": (p, "Left hemisphere, immersion-fixed, cryo- or paraffin-sectioned"),
"P4b": (p, "1 (never dropped)"),
"P5": (p, "Remaining right hemisphere (hippocampus, cerebellum, rest)"),
"P5b": (p, "frozen archive for the laboratory's follow-up"),
"P6": (p, "corpus callosum body at a defined coronal level"),
"P7": (p, "Continuous video of every animal (harvested and satellite), litter-housed with the dam, from P4 to harvest"),
"P8": (p, "any change after unblinding is reported as exploratory"),
"P9": (p, "interval from separation to freezing recorded for every animal and used as a covariate"),
"P10": (p, "if a readout moves with glucose, report it adjusted and unadjusted"),
"P11": (p, "Oligodendrocyte-lineage cells keep Wwox in the neuron-targeted line"),
"P12": (p, "Synapsin I Cre"),
"P13": (p, "Seizure suppression has not been shown in the neuron-targeted line"),
"P14": (p, "cannot succeed at 50 percent"),
"P16": (p, "beginning at P9"),
"P17": (p, "surgery contaminates tissue markers"),
"P18": (p, "body weight and crown-rump length at harvest"),
}
bad = 0
for k, (txt, q) in Q.items():
    ok = q in txt
    bad += (not ok)
    print(k, "MATCH" if ok else "NO MATCH", "|", q[:70])
terms = ["optic", "VEP", "visual", "retina", "hypothalam", "brainstem", "electron", "glucose", "feeding", "food intake", "sleep", "EEG"]
print("\nabsence/count greps (case-insensitive), myelin brief | pup brief")
for t in terms:
    print(f"{t:12s} {len(re.findall(t, m, re.I)):3d} | {len(re.findall(t, p, re.I)):3d}")
print("\nquotes not matching:", bad)
