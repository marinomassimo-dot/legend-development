# ADV-735 — result: the K01 candidate name repaired (not a registry batch)

Actor `orchestrator` (IT 59 successor), 2026-12-19. Decision: **repair**, the smaller of the two defensible readings of ADV-730's weakest call.

**What was found.** The K01 card and packet named the candidate «… with a prolyl-hydroxylase 'mimic' as the direction control: a mechanism experiment, not a treatment». The same card's own measured-result note states that a prolyl-hydroxylase inhibitor raises HIF, that whether this is the disease direction is not established, and that such an inhibitor «is a conditional arm and not a 'mimic'». The quotation marks hedge the word, but «as the direction control» still gives the arm a role the card's note withdraws, and the name is the one line a reader of the table sees first. So the name asserts what the note denies; the repair does not widen anything.

**Repair.** The name now reads «… with a prolyl-hydroxylase inhibitor as a conditional arm (the disease direction is not established): a mechanism experiment, not a treatment». Four places: `cards/K01_hif_axis_glycolytic_shift.packet.json` (name), `.card.json` (name, `input_sha256` rebuilt through `repurposing_bridge.build_card`; live == build_card(packet)), and the packet builder `case_it9_p6_hif_axis_20261030/build_packet_k01.py` so a rebuild cannot restore the old name. Not touched: the frozen ranking snapshots of 2026-10-30 (`ranking_it8_p9_20261029/snapshots/`, history), `ADV-730_result.md` (its quotation of the withdrawn name is a dated record). No registry, working-model or ledger file changed, so no batch id and no WM bump.

**Regenerated:** coverage, ranking, join (check OK; the join copy carries no K01 name), titles, ten view pages, DEPLOY.md, shareable package. The old name appears in none of the built pages. `copied_card_sentences --base development/main`: 4 replaced texts, 21 surfaces read, 0 still held; `check_cards.py`: 30 packets, 0 problems; ranking suite and `test_documented_commands` OK.

**So no future sweep re-queues it:** the K01 «mimic» item is closed by this repair; the word «mimic» now remains only inside the card's note that denies it.
