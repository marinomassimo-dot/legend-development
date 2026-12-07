# English translation of the state files: final Italian count, 2026-12-07 (IT49)

Measured with the residue counter of the translation job (word list, so an indicator, not a proof of absence).
Held chunks p03, p04, q08, q11, q12 and d11 were never retried; their content was not read for this count.

| File | Held lines | Other lines in held sections | Lines elsewhere (none is prose) |
|---|---|---|---|
| `disease-models/wwox/registries/claim_registry_current.md` | 0 | 0 | 4 |
| `disease-models/wwox/registries/paper_registry_current.md` | 40 | 39 | 2 |
| `disease-models/wwox/research/therapeutic_hypotheses_ledger_current.md` | 0 | 0 | 1 |
| `disease-models/wwox/research/discovery_ledger_current.md` | 118 | 49 | 37 |
| `disease-models/wwox/research/full_text_queue_current.md` | 185 | 35 | 12 |

## Sections that hold held lines

- **paper** (21): PAPER 057, PAPER 058, PAPER 059, PAPER 060, PAPER 061, PAPER 062, PAPER 063, PAPER 096, PAPER 097, PAPER 099, PAPER 102, PAPER 107, PAPER 108, PAPER 156, PAPER 157, PAPER 158, PAPER 383, PAPER 388, PAPER 392, PAPER 484, PAPER 546
- **discovery** (17): DL-MECH-036, DL-MECH-038, heading at line 1376, DL-METH-084, DL-THER-089, DL-BIO-085, DL-META-088, DL-BIO-090, DL-METH-097, heading at line 2670, DL-META-091, heading at line 2804, DL-MECH-092, DL-META-093, DL-MECH-094, DL-THER-095, heading at line 3085
- **queue** (11): FT-111, heading at line 5848, heading at line 5908, heading at line 7525, FT-175, FT-176, FT-177, FT-178, FT-179, heading at line 7937, FT-190

## Lines elsewhere, by kind (line numbers)

- **claim**, English word read as Italian: 321, 325, 557, 562
- **paper**, English word read as Italian: 195, 296
- **therapeutic**, English word read as Italian: 479
- **discovery**, script-read key: 83, 126, 160, 167, 175, 181, 187, 194, 201, 211, 218, 225, 232, 243, 258, 266, 276, 284, 295, 303, 429, 1902, 1938, 3666, 3676, 3687
- **discovery**, English word read as Italian: 113, 154, 244, 763, 1118, 3188, 3434, 3658, 4468
- **discovery**, proper name: 452
- **discovery**, label token: 810
- **queue**, script-read key: 2132, 2215, 3596, 3658, 3687, 4221, 4234, 4247, 4284, 4339, 4354, 4383

## Field keys still in Italian

- `Fonte`, `Priorità`, `Evidenza` and the other script-read keys wait for the alias decision (phase 2).
- `Reasoning chain` is renamed (BATCH_20261206_025), except one key on a held line.
- `Statement causale` is **not** renamed. Read as `Causal statement` it would change 14 join lead queries
  (10 terms gained, 19 lost, among them GRIN2A, NMDAR and DVL2), because `Causal statement` takes precedence
  over the reasoning-chain text. **Intentional exception (ADV decision, 2026-12-07):** it stays as a script-read key. Reopen only when the join
  reads both spellings, which needs the Strategy Lead's confirmation.
