# Blind recompute, 26-row control table

Code: `recompute.py` (stdlib only, run with `python3 -I recompute.py <path to INPUT_control_table_26.tsv>`). Printed output below is verbatim.

```
1 all: 21/26 = 0.8077; CP [0.6065,0.9345]; Wilson [0.6212,0.9149]
2 score<0.2: 6/11 = 0.5455; CP [0.2338,0.8325]; Wilson [0.2801,0.7873]
3 acc_first score<0.2: 1/3 = 0.3333; CP [0.0084,0.9057]; Wilson [0.0615,0.7923]
4 site units score<0.2: 4/9 = 0.4444; CP [0.1370,0.7880]; Wilson [0.1888,0.7333]
5 leave out 24361966: 6/11 = 0.5455; CP [0.2338,0.8325]; Wilson [0.2801,0.7873]
5 leave out 24568872: 6/11 = 0.5455; CP [0.2338,0.8325]; Wilson [0.2801,0.7873]
5 leave out 35005319: 1/3 = 0.3333; CP [0.0084,0.9057]; Wilson [0.0615,0.7923]
5 leave out 38400605: 5/8 = 0.6250; CP [0.2449,0.9148]; Wilson [0.3057,0.8632]
6 table: <0.2: A=6 N=5; >=0.2: A=15 N=0
P(<0.2|A)=6/21=0.2857; P(<0.2|N)=5/5=1.0000; LR=0.2857
```

## Results (k/n, proportion, 95% CP and Wilson)
1. All rows: 21/26 = 0.808; CP 0.607-0.935; Wilson 0.621-0.915.
2. Score < 0.2: 6/11 = 0.545; CP 0.234-0.833; Wilson 0.280-0.787.
3. Score < 0.2, acc_first: 1/3 = 0.333; CP 0.008-0.906; Wilson 0.062-0.792.
4. Score < 0.2, site as unit: 4/9 = 0.444; CP 0.137-0.788; Wilson 0.189-0.733. The two rows at X:108598870 and the two at X:108680956 each collapse to one aberrant unit. The 11 rows give 9 units.
5. Leave-one-source-out, for the score < 0.2 set: see the printed lines above. Leaving out 35005319 gives 1/3, and leaving out 38400605 gives 5/8. Leaving out 24568872 or 24361966 changes nothing, because neither has a row below 0.2.
6. 2x2 table:

| | A | N |
|---|---|---|
| score < 0.2 | 6 | 5 |
| score >= 0.2 | 15 | 0 |

LR = (6/21) / (5/5) = 0.286. No interval was requested, and none was computed.

## Rules chosen
- Threshold: "below 0.2" is strictly < 0.2 and "at or above" is >= 0.2. No row equals 0.2 exactly.
- Clopper-Pearson: computed by bisection on the exact binomial tails with alpha/2 = 0.025 per side. The bound is 0 when k=0 and 1 when k=n.
- Wilson: z = 1.959964, with no continuity correction. Bounds are clipped to [0,1].
- Display: 4 decimal places, with no rounding applied before any calculation.
- Item 4: the score filter (< 0.2) is applied to rows first, then rows are collapsed by site. A unit is A if any of its remaining rows is A. Every collapsed site pair has identical outcomes, so no mixed-outcome site arose.
- Item 5: sources are left out of the already filtered set (score < 0.2). All four sources in the table are listed.

## Inconsistencies / ambiguities
- Item 4's order of operations (filter then collapse, versus collapse then filter) is ambiguous. It makes no difference here, because the duplicate sites X:108598870 (0.15 and 0.06) and X:108680956 (0.04 and 0.02) are both below 0.2 in each pair. The pair at X:108620426 (0.96 each) is above 0.2.
- Cell N in the >= 0.2 stratum is 0. The LR denominator P(<0.2|N) is therefore 5/5 = 1, which is fine. The inverse ratio, or any LR for a score >= 0.2, would have a zero denominator and is not computable (division by zero).
- The table has a single acc_first source (38400605, 4 rows) and two sources with one row each (24568872, 24361966). Rows V21-V24 come from one paper, and 20 of the 26 rows (V01-V20) come from source 35005319. These counts are informational.
- Identical-looking rows (V07/V08, both 0.96, same site and outcome) are treated as separate rows in items 1-3, 5 and 6, as the brief specifies.
