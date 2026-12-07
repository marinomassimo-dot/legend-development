# The Italian placeholder on the shareable pages: diagnosis and smallest patch (IT_52, 2026-12-07)

Non-canonical, read-only diagnosis; nothing in the repository was edited by this note (the patch sits in this folder and in the meeting folder for the Strategy Lead, who owns the view code). Reference genotype class only; not medical advice. Requested by ADV 2026-12-07.

**Where the patch is.** ADV asked for it in `files/coordination/adv-codex-loop/meeting/`; that folder lives in the shared checkout and the session's isolation guard refused the write (Write tool: "edit the worktree copy instead"; shell: refused), so it was not worked around. The patch is `PATCH_shareable_sources_withheld_phrase.patch` in this folder, tracked on `main`; copying it to the meeting folder is a one-line `cp` for any actor with write access there.

## Duplicate check (by content)
HE's `HE-TO-STRATEGY-LEAD-CI-RED-20261207.md` and its addendum already hold: the failing test `ShareableAudit.test_prose_policy_pairs_names_status_and_paths_are_gone`, the symptom (the English shareable page carries the Italian placeholder 23 times) and the file at fault (`view/shareable_sources.json`, 16 lines). They do **not** hold: why the language swap cannot reach those lines, what the 23 are, a verified patch, or the other pages affected. That is what follows. HE's other two items (ranking assertion at `test_ranking_it8.py` 604; `fam_C_txt` wording) are not repeated.

## Cause (one cause, not three)
`view/shareable_sources.json`, `prose_policy`: the 16 `replace` texts (9 in `card_substrings`: indices 3, 4, 7-13; 6 in `lead_fields`: 0, 2, 4, 7, 8, 9; 1 in `lead_substrings`: 0) are English sentences that end in a parenthetical in **Italian**: `dato di una fonte non inclusa in questa versione`. It is not data and not a translation table: it is a string literal in the policy file, left behind when `338b2aa5f` ("Use English as the dashboard interface source") translated `withheld_phrase` but not the replacement texts that quote it.

Why no language reaches it: `repurposing_view.py::load_allowlist` (lines 520-562) localises the policy by taking the English `withheld_phrase` (`data from a source not included in this version`, key `ALLOW.withheld_phrase` in `view/i18n/ui_<lang>.json`) and swapping it for the page language, "also inside the English replacement texts that quote it". The replacement texts quote the Italian phrase, not the English one, so `a_ in x` never matches and the swap is a no-op on them, in every language.

## The 23, counted in `view/shareable_package/index.html`
| where | count | what |
|---|---|---|
| visible text (leads table) | 7 | the 6 `lead_fields` replacements plus the one from `lead_substrings`, once each |
| embedded page data (`<script>` JSON) | 16 | 9 card sentences + 7 lead copies, shown when a card or a lead is opened |
| total | 23 | all the same cause |

The same 23 appear in `view/index_shareable.html`, `.es.html`, `.de.html`, `.fr.html` and in the package page: this is not an English-page problem; the placeholder is Italian on every language edition.

## Smallest patch
`PATCH_shareable_sources_withheld_phrase.patch` (this folder; `patch -p1 --dry-run` is clean): in `view/shareable_sources.json` replace the 16 occurrences of `dato di una fonte non inclusa in questa versione` with `data from a source not included in this version` (exactly the policy's own `withheld_phrase`; position and case fit each sentence). No code change. Then rebuild the views and the shareable package (`repurposing_view.py --lang all` and the package builder), as for any view change.

**Verified without touching the repository** (copy of the research folder in a job tmp, patched, `repurposing_view.build(dr, "shareable", lang)`): Italian placeholder 0 on en, fr, de, es; the policy phrase appears 23 times on en, and localised on fr (23), es (23), de (34, the German phrase also occurs in other sentences).

## The test that would catch it
The existing test is red only because the English page lacks `withheld_phrase` (`assertIn`), and it looks at the English page only. A cheap addition, no build, over the committed pages:
```python
def test_no_italian_placeholder_on_any_shareable_page(self):
    pages = [DR / "view/shareable_package/index.html", *DR.glob("view/index_shareable*.html")]
    for p in pages:
        self.assertNotIn("non inclusa in questa versione", p.read_text(encoding="utf8"), p.name)
    for sec in ("card_substrings", "lead_fields", "lead_substrings"):
        for e in self.allow_pol[sec]:
            self.assertNotIn("dato di una fonte", e.get("replace", ""))
```
(Not run: the first loop is red today by construction; the second is green after the patch.)

## One more finding on the same view code (HE: "not traced further")
`SourceWordingFixes.test_goal_tiles_count_every_position_link` (line 1244) asserts `All {n} candidate-to-need links are counted`; the page sentence is now `repurposing_view.py` line 813, `goal_cross`: "The {total} candidate–need links are all counted, each once, ...". The wording drifted when the Italian source became English (`338b2aa5f`); the test is the stale side: change the assertion to the page's wording (or the string to the test's), nothing else is wrong. Not verified by a run.
