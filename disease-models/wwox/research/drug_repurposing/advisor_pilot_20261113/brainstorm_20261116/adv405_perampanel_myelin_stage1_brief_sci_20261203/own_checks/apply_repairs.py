import re,sys
p=sys.argv[1]
s=open(p).read()
def rep(old,new,count=1):
    global s
    assert s.count(old)>=1, old[:70]
    s=s.replace(old,new,count)

# Q1/N1 order sheet defined
rep("Every number of Section 8 is stated in the text; a short script that reproduces them is optional and the brief can be read without it.",
    "Version 1.1 (version 1 repaired after a cold read by a reader who had only this document; the changes and the open design questions are in Section 15). Two files travel with this brief: `design_table_adv405_standalone.py` and its output `design_table_adv405.txt` (every number of Section 8 is also stated in the text, so the brief can be read without them), and a one-page **order sheet** (defined in Section 2).")
rep("Version 1, a design brief: no experiment has been run and no result of this design exists.","A design brief: no experiment has been run and no result of this design exists.")
rep("the genetic background is stated by the funder in the order sheet that travels with this brief (an order sheet also names the test compound and the comparator; this document uses their roles only).",
    "the genetic background is stated in the order sheet. **Order sheet**: one page from the funder that travels with this brief and carries four items only: the identity of the test compound, the identity (or the required class) of the comparator, the genetic background of the pups, and a contact for questions; it carries no amount, schedule or exposure value. This document uses the compounds by role only. Without the order sheet no work can start.")
# C1 age range
rep("No published record places a reversible, systemic AMPA-receptor block in a healthy mouse between P7 and P17 with a stage-by-stage count (Section 13, absence statement with its corpus and date)",
    "No published record was found that places a reversible, systemic AMPA-receptor block in a healthy rodent between birth and P21 (the range searched) with a stage-by-stage count (Section 13, absence statement with its corpus and date; the interval of interest for later stages is P7 to P17)")
rep("only if the first comparator fails its checks or if O1 or O4 occurs","only if the first comparator fails its checks or if O1 or O4 (Section 10) occurs")
# T3 TCF7
rep("newly formed (BCAS1, TCF7) UP","newly formed (BCAS1 and TCF7, a transcription-factor marker of premyelinating cells that this study does not use) UP")
# T4 SV2A
rep("an SV2A-ligand class is the working choice, Section 4)","a class that binds SV2A, a protein of synaptic vesicles, is the working choice, Section 4; the order sheet names it)")
# T5 sentinel and T6, T7
rep("- **Litter as block**","- **Sentinel**: a pup that is exposed exactly like the counted pups of its arm but is **not counted**; it is used only to measure engagement in tissue (Section 6).\n- **Origin tags and depth labels** (used in Sections 10 and 13): [E:S#] a cited source (S1 to S9, Section 13) states it; [P:S#] a source states part and the rest is inference; [N] this brief's inference with no source. Depth: BODY (results and legends read by the programme), BODY-partial, ABSTRACT (abstract only), CITATION (cited by another source only).\n- **Litter as block**")
rep("- **UNCONFIRMED** marks a feasibility statement only the laboratory can settle; for each one the laboratory writes down its position before the first animal and before unblinding (Section 12).",
    "- **UNCONFIRMED** marks either a feasibility statement only the laboratory can settle (for each one the laboratory writes down its position before the first animal and before unblinding, Section 12) or a statement of evidence that the programme has not verified.\n- **I1, I2, I3**: the three cases of the activity index, defined in Section 5. **K1, K2, K3**: the three contrasts, defined in Section 9. **Arm Cb**: the optional second comparator (Section 4).")
# C7
rep("it is before any seizure could occur in a wild-type mouse (there is none), and it is the age at which the activity route (E2a) should have had its effect.",
    "it is an age at which a healthy wild-type mouse has no seizure to confound the readout, and it is the age at which the activity route (E2a) should have had its effect.")
# Q3 exposure days
rep("it must be stated before the first animal. The laboratory chooses route",
    "it must be stated before the first animal, and the number of exposure days is reported with the result: the programme reads a P8 result as \"after N days of exposure\", because a longer exposure favours the accumulating route (E1) and a shorter one the activity route (E2a). The in vivo reference manipulation began at P2; no minimum is set here (UNCONFIRMED what a pup can tolerate from which age). The laboratory chooses route")
# Q6 cross-fostering, Q7 blinding
rep("**Allocation and exposure route fix the unit.**",
    "**Roles and blinding.** Arm letters are assigned by a person who neither doses, harvests nor scores and who holds the key; labels on animal records and tissue are neutral numbers. The person who doses necessarily knows the arm (the vehicle may look the same, the route may not), so that person does not handle tissue or counts afterwards. Harvesters and scorers are blind to arm. The random list is written by the key holder and is not shown to scorers. Cross-fostering or litter standardisation is allowed only if applied the same way to every litter and recorded.\n\n**Allocation and exposure route fix the unit.**")
# Q8
rep("genotype confirmation (wild type)","strain identity, and genotype confirmation only if the background segregates a modified allele")
# Q11 required / optional
rep("**Counting rules.**","**Required and optional counts.** Required: newly formed (both markers), Pdgfra, Olig2, CC3 in Olig2, NeuN and tissue size. Optional but pre-declared before the first animal: the EdU proliferation count and the EdU survival cohort; without them O3 is read on CC3 and Olig2 density alone and O6 is \"not read\".\n\n**Counting rules.**")
# Q9/Q10 lab-only additions
rep("the number of calibration animals, the number of litters beyond 8,","the landmark that defines layer 4 at P8 and the section plane, the share of animals recounted by a second scorer with its agreement statistic and floor, the statistical software, the number of calibration animals, the number of litters beyond 8,")
# Q4 tolerance rule
rep("(no tolerance is given here, by design).","(no tolerance is given here, by design). One logical rule bounds it: the tolerance must be **narrower than the reduction of the index in arm T itself**, otherwise a match cannot be told from no match; a laboratory whose instrument cannot meet this reports case I3.")
# Q5/C6 engagement limits
rep("- **The comparator** has no AMPAR engagement; its check is the AI of Section 5.",
    "- **What the sentinels do not show.** Engagement is measured in 4 sibling pups of arm T, not in the 8 counted pups themselves; that the counted pups were engaged to the same degree is an assumption that rests on the same litters, route and window (UNCONFIRMED). The floor of \"verified\" is stated **with its reason** and reported with the result; a result at a low engagement can never be called FLAT (Section 9).\n- **The comparator** has no AMPAR engagement; its check is the AI of Section 5.")
# Q12 analysis
rep("If the contrast needs the AI as a covariate (K3 in case I1), the model adds the animal's AI ratio as a covariate; the permutation test is then run on the residuals; the covariate is declared before the data.",
    "The primary analysis uses the log counts as measured, with **no covariate**: the match is established by validity condition (ii), not by adjustment. A **pre-declared sensitivity analysis** adds the animal's AI ratio, sex and harvest weight (a linear model of the log count on these covariates, slopes estimated within arms; the exact permutation of the arm labels is then run on its residuals; the laboratory states its software before the first animal). A label that holds in the primary analysis and fails in the sensitivity analysis is reported as such.")
# C3 log sizes and C5 df
rep("for a 15 percent change (0.140): 0.093, 0.080, 0.121; for 10 percent (0.095): 0.063, 0.055, 0.082.",
    "for a 15 percent rise (log size 0.140; a 15 percent fall is 0.163): 0.093, 0.080, 0.121; for a 10 percent rise (0.095; a fall is 0.105): 0.063, 0.055, 0.082. The log sizes are those of the percentages as printed: 26 percent lower 0.301 (equal to a 35 percent rise, 0.300), 20 percent lower 0.223.")
rep("pooled over the three arms with the Holm first-step threshold 0.0167, 8 per arm, **1.74**;","pooled over the three arms (21 degrees of freedom, because the SD is pooled over all three arms) with the Holm first-step threshold 0.0167, 8 per arm, **1.74** (a two-arm test with 14 degrees of freedom at 0.0167 would need 1.81);")
# FLAT needs engagement
rep("(i) For any contrast that involves T: engagement verified by the laboratory's own criterion (Section 6).","(i) For any contrast that involves T: engagement verified by the laboratory's own criterion (Section 6); FLAT additionally needs the engagement to have been reported at the stated floor.")
open(p,'w').write(s)
print('ok')
