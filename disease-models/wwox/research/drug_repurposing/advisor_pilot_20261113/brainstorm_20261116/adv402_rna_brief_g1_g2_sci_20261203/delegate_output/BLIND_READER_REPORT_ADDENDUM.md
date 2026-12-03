# Blind-reader addendum: claims D1 to D5

Sources used: `ADDENDUM_CLAIMS_TO_AUDIT.md`, `G1_ADDENDUM_LINES.md` (keys K1 to K4), and the context paragraph of `CLAIMS_TO_AUDIT.md` (V1 = 222, V2 = 109, junction between cDNA 244 and 245, exon lengths 43, 201, 202).

Tally: SUPPORTED 3 (D1, D3, D4); PARTLY 2 (D2, D5); NOT SUPPORTED 0; OVERREACH 0.

## D1. SUPPORTED

- K1: "Transfection with pSpliceExpress empty vector shows a 200 bp band consistent with the rat insulin exon sequence length." The legend says "pSpliceExpress has nothing inserted between the control rat insulin sequences" and names an "Agarose gel".
- K2: "The lower band of 235bp was the same in both cases and represents the insulin exons". Also "Two bands were observed on gel, one of 235bp corresponding to the insulin exons".
- Primers: the file header says "The primers behind these two bands are not given in the text read (they are in supplementary tables that were not reached)". K2 names "S2 Table Primers sequences used for generation of minigene reporters" as not read. K1 has no primer sentence in the lines.
- Consequence: with no primer pair stated, neither band can be compared with 222 or 109. This follows directly.
- Small points:
  - K2's lines say "on gel", not "agarose". Only K1 says agarose.
  - K1's band is the authors' reading ("consistent with"). The lines do not give K1's host cell.
  - K2's text calls 235 bp "the insulin exons". It does not say 235 is the empty-vector product of a named pair. The "present in the pSpliceExpress" wording is the closest.

## D2. PARTLY

- Arithmetic REPRO from K4: TGFB2/COL5A1 pair, exon-2 primer exact at cDNA 93-112; exon-3 primer best placed at 276-295; 295 − 93 + 1 = 203. V1 from K4: 360 − 139 + 1 = 222.
- Gaps between the bands and those lengths:
  - 200 is 3 below 203 and 22 below 222.
  - 235 is 13 above 222 and 32 above 203.
  - The two bands are 35 nt apart.
- Supported: "of the same order" holds, since both are within about 30 nt of 203 to 222. The claim's own hedge, that it "is not a measurement of the length of this vector's exons", is correct.
- Not supported: "consistent with vector exons close to native in length". The primers behind the bands are unknown, and the two bands differ by 35 nt, so they cannot both be the product of one native-length pair. They come from different primer pairs, or from gel sizing error, or both. Agarose-gel sizes are coarse. At the ±13 to 22 nt level the lines do not distinguish "close to native" from "differs by a dozen nt".
- The 203 itself depends on a placement with 2 mismatches (see D4), and the claim carries the conditional "if its exon-3 primer sits at cDNA 276-295".
- Narrower statement: two gel-estimated empty-vector bands (about 200 and 235) lie within about 30 nt of the native Ins2 lengths for plausible primer pairs; the pair behind each is not stated.

## D3. SUPPORTED

- K4: "V1 ... forward exact at cDNA 139-158, reverse exact at 342-360 (reverse strand): product 360 - 139 + 1 = 222 nt. V2 ... forward exact at 192-215, reverse exact at 279-300: 300 - 192 + 1 = 109 nt."
- Both numbers REPRO. Both primers of each pair are exact on Ins2. "Neither V1 nor V2 has an exact match on Ins1".
- Primer lengths from the positions: 20 + 19 for V1 and 24 + 22 for V2. These are consistent with the offsets in the context paragraph:
  - 244 − 158 = 86 and 244 − 215 = 29 for the forward primers.
  - 342 − 245 = 97 and 279 − 245 = 34 for the reverse primers.
- What it shows: these are geometry on the Ensembl Ins2 reference (446 nt). It does not test whether the vector's exons have those lengths. The claim says "from the Ensembl cDNA positions" and stays within that.

## D4. SUPPORTED

- K4: the printed exon-3 primer `AGGTCTGAAGGTCACGGGCC` "has no exact match on Ins2: its best placement is the reverse strand at cDNA 276-295 with 2 mismatches, at its positions 16 and 17 from the 5' end (5th and 4th from its 3' end); the reference reads `AGGTCTGAAGGTCACCTGCC`". "3 mismatches at its best placement on Ins1".
- Arithmetic, my check:
  - The primer is 20 nt. Positions 16 and 17 from the 5' end are 5th and 4th from the 3' end (20 − 16 + 1 = 5; 20 − 17 + 1 = 4). REPRO.
  - On the reverse strand, 5' end at cDNA 295: position 16 pairs 295 − 15 = 280, position 17 pairs 295 − 16 = 279. This matches "cDNA 279 and 280".
  - Comparing the strings, positions 1 to 15 are identical. Positions 16 and 17 read G, G in the printed primer and C, T in the reference. That is 2 mismatches.
- "Printed in two papers": K3 gives TGFB2 (Gordon 2024) and COL5A1 (Junkiert-Czarnecka 2025) with the same sequences. The COL5A1 labels are swapped, as K3 notes.
- V2 reverse `TGCCAAGGTCTGAAGGTCACCT` is stated at cDNA 279-300, 3' end pairing with 279, with "0 mismatches on Ins2 and 3 on Ins1". So 279 and 280 are the 1st and 2nd bases from V2 reverse's 3' end. The claim says "two positions at its 3' terminal region". More precisely, they are its last two 3' bases, so the position is more severe than "region" suggests.
- K4 gives the two readings: "(a) the vector's exon 3 differs from the Ensembl reference at cDNA 279-280 ... (b) the printed primer carries a typing or design difference and works with two mismatches. The text read does not decide between them." The claim's "the lines do not say" is correct.
- "V1 ... is not affected": V1 reverse is at 342-360, outside 279-280, and both V1 primers are "exact".

## D5. PARTLY

- Supported:
  - "222 not reached, 109 not reached" is consistent with K1 to K4. No primer pair is given for the bands, and K4's mapping is on the reference, not on the vector.
  - The bands "about 200 and 235 bp, primers unstated" are REPRO from K1 and K2.
  - The caution at V2 reverse's 3' end follows from D4: the mismatch is at its last two 3' bases only under reading (a).
- Overreach or unverifiable:
  - "Of the order expected" is the loose D2 reading, with the 35 nt difference between the two bands left unexplained.
  - "Only the vector sequence (or the laboratory's own empty-vector test of V2, section 15.1 item 11 of the brief) can settle" is a design assertion. The brief section is not in the folder, so it cannot be checked.
  - The lines also allow other routes in principle: the gel size from either paper using the printed pair, which these lines do not give, or the Addgene sequence, which is login-gated (C3). The claim therefore reads stronger than the lines.
- Missing from the claim: reading (b) is as consistent with the lines as (a). A published primer that works in vectors despite 2 mismatches 4th and 5th from its 3' end would not imply a vector difference. Nothing in the lines says the printed primer was shown to work.

## Counterevidence

- Against D2: the bands' 35 nt spread, and K1's own sentence is "consistent with the rat insulin exon sequence length", not a stated number for native length.
- Against D1 and D2 together: K1's inserts give 425 and 464 bp products from a 200 bp empty vector. That is 225 and 264 nt above 200, which is not checkable here without the insert lengths.
- Against D5's caution: K4 says V2 reverse has "0 mismatches on Ins2". If the vector is native Ins2 at 279-280, there is no V2 problem at all.
- For the caution: the printed primer matches neither Ins2 nor Ins1 exactly (2 and 3 mismatches), so the published primer is not a clean check of the reference.

## Ambiguities

- Offsets in the context paragraph: forward primers use 244 minus the 3' end position (86, 29), while reverse primers use the 3' end position minus 245 (97, 34). Under one consistent convention the reverse offsets would be 98 and 35. This does not change V.
- K1: "200 bp" and "235bp" are gel estimates. Which primer pair, which host and which replicate are not stated ("conducted 2 times", unit undefined).
- K4: "best placement" with mismatches depends on the aligner. The positions 279 and 280 are the 4th and 5th bases of the printed primer but the 1st and 2nd of V2 reverse, so the same two bases weigh differently for the two primers.
- "The vector's exon 3" in reading (a) is not defined by any line. The vector is derived from an Exontrap vector of rat origin, but the lines do not say it is Ins2.
