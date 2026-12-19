# ADV-695 result (HE, 2026-12-19): both. The block message now names the person word; the row says the precheck lists every blocked line

Not medical advice; harness only. Changes: `scripts/public_release_gate.py` (message text of the two person-marker rules only), one planted-case test in `scripts/test_public_release_gate.py`, the suite size and a comment in `scripts/test_public_release_gate_cache.py`, the README habit row of ADV-690. No pattern, window, pre-check, finding key or severity moved; no allowlist.

## 1. The cheaper rival was real, and it is not enough alone
The precheck on a file lists **every** blocked line, not the first (my own ADV-690 note drew three at once, lines 6, 9 and 12). So the row "run the local gate; it finds every line" is true and ships (it is now in the habit row). What it cannot do is say which **word** on a line is the gate's: the ADV-689 trim removed two nouns and the gate had flagged one. Three blocked lines in one day at one mechanism (the sweep script, my first draft of the ADV-690 note, the orchestrator's ADV-693 file twice) meet the condition I wrote for reopening.

## 2. What was built and what it cannot leak
The CLINICAL_CASE and GEOGRAPHIC_CASE findings each end with `Person word: '<word>'`, where the word is the match of the gate's own person-word list (trimmed, whitespace collapsed, at most 40 characters). **The clinical or place term it was paired with is not named and a test pins that:** the planted case checks that a pairing with a drug name, a dose figure or a country never puts the term in the message. That separation is permanent and on its merits (a dose or a country can come from a real sentence into a public CI log); the person word is a word of a closed list and adds nothing the file and line did not already show. Live on the ADV-689 instance: the message names `proband`, the one word to remove; `subject` is not named, because it was never a gate noun.

Side effect, stated: findings are deduplicated by (severity, code, path, line, message), so two different person words on one line now give two findings instead of one. More information, not less sensitivity.

## 3. Cost, measured as it was run
A message-only change in a scan function moves the guard digest. Done as the 2026-12-07 message change was: the digest set with the attestation comment (guards re-read; only message text changed), the base suite size updated (142). A first digest contained a three-letter string the sensitive-vocabulary test forbids in the source; I shortened the message wording to get another digest rather than touching the test. Gate suite 142 OK (23 s), cache and differential suite 17 OK (120 s), plus the normal landing and one release gate (about an hour, one of about forty today).

## 4. Not done
No naming of the clinical or place term, ever; no change to which words are person words; the ADV-689 and ADV-690 files untouched.
