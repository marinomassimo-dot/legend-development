# Blind second reader — brief (ADV-361 case B; legend-delegate, sonnet, effort medium)

You are an independent verifier. You do not know what the Orchestrator found and you must not look for it in the repository:
do NOT open any file under `disease-models/` or `.claude/worktrees/` and do not search the repository. Work only with
public sources by plain requests (PubMed through the tool, Europe PMC REST at ebi.ac.uk/europepmc/webservices/rest,
bioRxiv/medRxiv through Europe PMC with `SRC:PPR`). No account, no spend, no contact with any person or service beyond plain
GET requests with the generic client name `research-client/1.0`. Do not send any e-mail address to any service.

## Question
Between 2026-09-01 and 2026-12-02 (publication date or database entry date; use both), has any publication or preprint reported a
**WWOX-deficient model** (mouse, rat, zebrafish, fly, cell culture, organoid, or donor-derived system: Wwox null,
knockout, hypomorph, conditional knockout, knockdown, or biallelic loss) that was exposed to a **fasting-type
intervention** (fasting, caloric or dietary restriction, ketogenic diet, ketone supplementation, glucose restriction or
deprivation) **with a seizure, seizure-threshold or epileptiform-activity readout**?

## What to do
1. Design your OWN query set (at least 8 distinct strings: gene and model-name synonyms such as Wwox, WWOX, WOX1, "WW domain-containing
   oxidoreductase", WOREE, SCAR12, DEE28; exposure synonyms; readout synonyms such as PTZ, kainate, flurothyl, EEG, spike-wave, audiogenic,
   electrographic, burst). Run each on PubMed AND on Europe PMC (full text where open access) AND on preprints. Record string, corpus, date of
   run, hit count.
2. Instrument check: for each string family also run it without the date window and report the count, so a zero is not
   an artefact of a selector that matches nothing anywhere.
3. Open every hit inside the window at primary level (full text where reachable, otherwise abstract and say so). For each hit give: PMID or
   preprint id, species and preparation, replicate unit, exposure, readout, and one verbatim sentence from the source (quote) that settles whether it
   meets the question. A co-mention (gene named in a table, a citation list, or a Discussion sentence) is not a measurement; label it CO-MENTION.
4. Also list separately any window item that is clinical (patients with WWOX-related epilepsy and diet therapy) or that has a WWOX arm without a
   fasting arm, without judging them.
5. A 403 or a challenge page is a result: write it down and use another route; never work around a refusal.

## Output
Write one file `second_reader_report.md` in the folder named by the dispatch. Sections: query table, instrument check, per-hit table, and
a closing line that says exactly one of: QUESTION ANSWERED YES (list the items), NOT FOUND AFTER the strings above (give corpus and date), or UNDECIDED
(say why). Never write "never". Include no dose, regimen or concentration of any intervention and no individual-level patient detail. Nothing here is medical advice.

_Edited 2026-12-07 (HE, release gate): one wording for a cell system in our own prose now reads "donor-derived"; meaning unchanged._
