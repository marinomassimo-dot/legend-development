import re
import sys

p = sys.argv[1]
s = open(p).read()


def rep(old, new, cnt=1):
    global s
    assert s.count(old) == cnt, (old[:60], s.count(old))
    s = s.replace(old, new)


rep("| Control for the hairpins | 8622 | P{CaryP}attP2, \"3rd chromosome attP docking site\"; no hairpin | the source's control; carries no UAS element, so it does not match the UAS load of a hairpin arm (Section 11) |",
    "| Empty docking site | 8622 | P{CaryP}attP2, \"3rd chromosome attP docking site\"; no hairpin | the source's control; carries no UAS element, so it does not match the UAS load of a hairpin arm; used here only in the optional source-style arm S (Section 4.2) |")
rep("A neutral hairpin at the same site is the alternative: BDSC 35785, VALIUM20-mCherry.RNAi at attP2, targets a gene absent from the fly (its background genotype differs: sc, sev; Section 11) |",
    "BDSC 35785, VALIUM20-mCherry.RNAi at attP2 (same vector and same site as both hairpins), \"dsRNA for RNAi of mCherry\", a gene absent from the fly, is the neutral hairpin of the primary design; its background genotype differs (sc, sev; Section 11, G3) |")
rep("the source used it (as amyloid-free partner); the laboratory reads the use notice before choosing it.",
    "the source used it as the amyloid-free partner; the laboratory reads the use notice before choosing it, and may substitute another neutral UAS element of its choice.")
rep("it cannot be combined with the third-chromosome hairpins by this scheme without a recombination step |",
    "it needs a different crossing scheme from Section 6 because it sits on the same chromosome pair as the hairpins |")
i = s.index("**4.2 The arms.**")
j = s.index("Block B carries one copy of Abeta42")
new42 = '''**4.2 The arms.** Every arm of the primary design carries exactly two third-chromosome UAS elements, one on each homologue, so the shared driver has the same number of competing targets in every arm (Section 11, guard G1). The neutral hairpin (mCherry, BDSC 35785) and UAS-LacZ (BDSC 8530) are the two neutral elements. Block A (amyloid-free) and Block B (amyloid) use the same four arms:

| Arm | First third chromosome | Second third chromosome | Purpose |
|---|---|---|---|
| 1 | neutral hairpin (35785) | UAS-LacZ (8530) | matched-load control |
| 2 | Wwox hairpin (51747) | UAS-LacZ | Wwox knockdown alone; reproduces the source's baseline |
| 3 | neutral hairpin (35785) | Ldh hairpin (33640) | **Ldh alone, Wwox intact: the missing arm** |
| 4 | Wwox hairpin (51747) | Ldh hairpin (33640) | the source's double-hairpin arm |
| S (optional) | empty attP2 (8622) | UAS-LacZ | the source's own control, carrying one UAS element instead of two; run once, to compare with the published curves, never as the reference of Section 10 |

Arm S is the source paper's control (its control arm carries one UAS element, its Wwox arm two), which is why it is not the reference here: with arm S as reference, a hairpin-load effect and a Wwox effect cannot be told apart. In the source's Ldh panel the control and Wwox arms had a wild-type third chromosome as the second element, so its double arm carried two UAS elements and its other two arms one.

'''
s = s[:i] + new42 + s[j:]
rep("(ii) **Reference arm:** the Wwox effect is read against the matched-load control (arm 1b); arm 1 is reported beside it.",
    "(ii) **Reference arm:** the Wwox effect is read against the matched-load control (arm 1); arm S, if run, is reported beside it.")
rep("O2 INTERACTION, Block A** | baseline holds; Ldh hairpin shortens-reversal confined to the Wwox arm with interaction interval excluding zero; Ldh alone has no effect |",
    "O2 INTERACTION, Block A** | baseline holds; the Ldh hairpin restores part or all of the shortened lifespan in the Wwox arm only, interaction interval excluding zero; Ldh alone has no effect |")
open(p, "w").write(s)
for m in re.finditer("1b", s):
    print(s[max(0, m.start() - 140):m.start() + 100].replace("\n", " "))
    print("--")
