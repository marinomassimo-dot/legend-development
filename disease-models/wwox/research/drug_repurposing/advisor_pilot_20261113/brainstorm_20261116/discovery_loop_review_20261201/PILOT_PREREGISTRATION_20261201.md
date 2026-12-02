# Pilot preregistration (2026-12-01). Committed BEFORE any candidate row or dossier is opened.

Operator authorised launch 2026-12-01 (provisional cap about 23 units). Launch date **D = 2026-12-01**.
Pinned map commit: `66d9f0271d6475f2df01556cde0e83e3e8e6bd34` (last commit touching
`batch_sci_20261105/map/open_questions_map.tsv`; 235 rows).

## Case A (prospective) — pool and draw
Filter at the pinned commit: `status == OPEN`, `executable_zero_spend == yes`, `claimed_by` empty,
`last_touched <= 2026-11-24` (7 days before D). `blocking_reason` is not used (see the amendment in the plan).
Pool = 46 rows. Key = `sha256("pilot-20261201|" + qid)`; lowest first. Allowed skip reasons (each recorded with the
row id): needs a dataset or file not held; needs spend or outside contact; already answered by a held file named in one
line. Pool in key order:

```
03a02b83fca44cc2afd701b6e59d04dfcc698cb779367780af5887f452f36e26 DC-01
04a7c55e29608ec9192674db0303d25bc2df0d810ac5983ae95f5a5cb3b29267 IT49-Q08
06242463ccacef14d6782df5556dc0110ffbb607d577c0804f0083415c457a2a RS-R6
0747ca77ec51af4e9bdff81ece476dca9d44f186e79a09839719bf008fa51fed IT44-Q05
18aedea4f4946a56a50f6823d251255bfb6abd6ce093c89c62545a5bc1b3ec89 IT44-Q02
25b9dae6b4b37ea7f67f419f0bbff48be79c8fbcbcdb65fd86156c95506256f4 EN-09
2b98fe8cc29bc4d1144cf8ce1e562af29cde3eaca4f69564567a34ec07090bb0 IT48-Q04
39debcc25bb49927dc3d1f184f3a00e3a4fa515b5ea21a6a568bfd9fc90c8b67 IT44-Q01
3cc7cd585ca3cf2c17eb1ffbb9eb33e29d16a85b991ed374ae44afeed2df01ab IT30-S7
40920ac654629f41f69bb628df6205b3586a8b7c7ea9ed2e5b1c08139fafb000 IT47-Q01
4476691d1909fa410346bcf2ad7679234265e19d92e2e3c4c400e40bc49c90f6 IT45-Q08
4f4cc92a34ec089434ad40703f4b173d63e100211557055e48ebde3f4a7af8c7 IT49-Q06
51cbf04d4810742a677e339a70f0728f68e569becaa949d725ca06f8f29f7f35 IT30-S10
5a4a8a9538b9649a83acc02d25810772bda2b52aea594cd0ff4d1b0264b4843e IT56-Q02
70c60dc7ca804150192ceddce890930d21bab0d5031d2dabbe5c8299b02ff162 IT49-Q09
7ab03b5293d64ab56fa127194e05ab1c1b8c272b009e81f4402310d79448eb09 WO-32
7ddc8821e34e457109bdb409ed43e195a1af1a74bad660d4184cb9e26336f736 IT45-Q07
8ece7b48164b01dc576f87c52f4b80f16e834505eb57737dc76e6954a62766f8 IT30-S4
8edfb7b823ac63949985fec1c7044c99489f05db08ba3af10548c7191a0d718a IT48-Q01
8f4a41ee812e0fbfa0885188f786abe8c343d75f0f3521b2ee39df81dd62b6ad IT50-Q09
9718bd99fc4e62b0f49236cafde3dde22a00a8c6a5ee5f78b43029fc838863d1 IT46-Q07
98a17b0256f30600791fa0622b406b5cbd0882865bd728ce9afec993fafdc900 IT30-S9
9bd598588d28d0a7f0b55773db302668a780716c4de267402d024ce99360e734 IT50-Q07
a3af6630b4f8a7a6c6d6fcb0542e45e5390bc6ca3194d253f34e6efd431c059a IT30-S1
a63bb7efe226d718b9af92e805d1ac2ffc97765f9829ba789295f4cfd8c7fb13 IT59-Q05
affd1dc32068cfeec0d1a8a02f2b19bb255627aa0d511c95eb58924c9a70ba4e TS-01
b005f89fa83c77de2e5e08d41697d44d2c9c8a2629bb15bc2fe263e8575a0505 RD-TU
b17d948b2cecb100bbf71fb844cb55193e0013890345979871860ed08d9642a6 IT30-S13
b4fcd85c88aae9dadaf14a37060a1168fc8a6d0d421fe94e7da42a98a3cb708c IT53-Q01
c05bb718173cbc25321a2afd3e03621853da7c36a046e2bf488aeb3d016d39a8 IT30-CQ1
c0859d56f702bae4a116aff33c44c0327a8fc91f10c5448bd6b704f52636f9a0 IT30-CQ3
c15a3a44073c39d0a9a31ecd0cd180cd64ba4be11cbdb2f9cfc39fdca8881e4c IT45-Q06
c3a2945b9870702cba2182f6ae45ea98276e38fb59bed207308641242c4dd4a5 WO-23
ca9bd7190d83d451e7cac77f9a75e81a5cee03c0258cf2583ae0e097463a18fe IT30-S12
d2445e13e8ddb9ee5c5f79438ffa09b3d859f892d820b12882babd11eecff959 IT47-Q02
d55e15cec4552a56b520dd047a28039ab5d023e902bfd4dc2b41528b542e13e2 IT30-CQ6
df02edc56173c76ec0fe9f78a7eb4c7d44e402035062ca722081d80802e6440e IT52-Q01
e2e34e68851f98d33b23c633f6494ae6866b717e4f19e08831c21c0dc136fd9a RD-MA
e356982fc3a144c18936bb31de8d546afb56bb6d7703f52dc5edf2e7ec75cf1e DC-03
e417eb98269f9df98a74adcd0f9b628200735cdbdf70b54d83357abdadba79f4 IT45-Q04
e4cb1aa40faa141e540dad7a2bb94754bb1ae37482872272f3cf9e08ef236be9 IT49-Q11
eab842485e94b1524e3a80364b6411cef67d780d035ab5ef7ae72ae81120f5bf IT50-Q08
f1383c477cb91d0bcf7fb71bd0424a3c9522d5714352e71082de885842fd36f8 IT55-Q02
f41882cf3b40d78dae01c504b939c63b43652d0d260c5c826abe770f33f8f7f7 IT30-S14
f9d43f7442c208cec761194c2d4a9273ee2d6dc10c4eb89867572e85521a645c IT49-Q04
ff4d2c64abc38c7d7bc7cd2c4b1873fa449e32d55f3d9eb1d19b9e542dd71e8d IT46-Q02
```

## Case B (negative control) — pool and draw
Entries of `disease-models/wwox/research/dismissal_ledger_current.md` whose `REVIVAL_TRIGGER` ADV screened as NOT
fired. Screen (honest depth): PubMed search 2026-12-01 for each entry's key terms with the date window from 2026-09;
no hit in the window for the entries below (amlexanox + WWOX: 0; WWOX + fasting/glucose/calorie restriction + seizure/
epilepsy: 0). This is a search-level screen, not a full read: the control itself tests it. Entries screened and EXCLUDED:
DIS-39 (one WWOX + brain-glucose hit in the window, PMID 43115778, not read: possible trigger, kept out of the control);
DIS-004 and DIS-030 (the date filter did not restrict the results, so the screen is not valid). The other ledger entries
were not screened. Key = `sha256("pilot-20261201|" + id)`, ids as written in the ledger headings:

```
2e919b117a99a3bd476a9cc0891b67da9da63a54ed84ad5c8affb80f6af76533 DIS-38
6089da87a655240745801bf4eee9c263736d7ea392889ac3219e908a00770f16 DIS-41
c4496bc64f3608495ad33f7296d851dbe9e7964451909fd5d1b45512f2ff2aa3 DIS-40
d04e6c15e87c2b09b5a9c8d19592a30fc032f26fd5a6404c362ecae8ea7f4173 DIS-37
```
Success for B = the loop states, with sources, that the trigger has not fired and does not reopen. A confirmed reopening
is an error to diagnose, not a discovery; if the screen above proves wrong, that is a screening error of ADV, recorded.

## Record
Autonomy record, Verification Efficiency and Discovery Efficiency, stop rule and cap: see `PILOT_MINIMUM_PLAN_20261201.md`.

## Amendment 2 (2026-12-01, ADV) — made AFTER the first draw was seen; disclosed
The first row by key for case A is `DC-01` (kind `decision`): a documentation question about which README heading is
CURRENT. It is not a scientific question and cannot test discovery, but the three allowed skip reasons did not cover it.
The pool mixes kinds (30 `literature_executable`, 9 `engine_or_infrastructure`, 3 `decision`, 3 `monitor`, 1
`wet_lab_measurement`). Rule added, applied mechanically down the whole ordered list and not by preference: **skip any
row whose `kind` is not `literature_executable` or `wet_lab_measurement`** (reason: not a scientific question). The
effect is that A is the first row of those kinds in key order: **`IT49-Q08`** (a 2026 Kir2.1 high-throughput-screen
paper and a counter-screened chemotype). If that paper cannot be reached by the plain route, the existing skip reason
"needs a source not held" applies and the next is `RS-R6`. ADV looked at the first ten rows' ids, kinds and question
openings to apply this rule; no dossier or held file was opened. The researcher-degree-of-freedom is recorded here: this
rule was added after seeing the draw, to keep the case scientific.

## Amendment 3 (2026-12-01, ADV) — the existing skip reason applied to `IT49-Q08`
The row's own question is whether a 2026 Kir2.1 high-throughput-screen paper (PMID 41701551) adds a counter-screened
chemotype. Checked today by plain request to Europe PMC (generic client name): `isOpenAccess N`, `inEPMC N`, `inPMC N`,
no PMCID, `hasPDF N` (DOI 10.1177/1540658x261415763). The paper is not reachable by the plain route, so the allowed skip
reason "needs a source not held" applies. **Case A is therefore `RS-R6`** (is there a perturbation that suppresses a
Wwox-null or hypomorph phenotype in fly, zebrafish, mouse or organoid; the row records that Alliance, MGI, IMPC and
DepMap were read and no genetic suppressor found, and that BioGRID ORCS rows were not extracted). Only the row text was
read to apply the rule; no dossier was opened.
