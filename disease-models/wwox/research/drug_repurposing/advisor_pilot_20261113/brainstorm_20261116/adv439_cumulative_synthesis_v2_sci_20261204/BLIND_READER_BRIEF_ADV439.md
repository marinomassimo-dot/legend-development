# Blind reader brief (ADV-439)

You are a blind reader for a research programme's operator page. Read ONLY these two files and nothing else (do not search the repository, do not open any other file, do not use the web):
1. `delegate_blind/INPUT_OPERATOR_PAGE.md` (the page)
2. `delegate_blind/INPUT_CITED_LINES.md` (verbatim extracts of the lines the page cites, keyed by the same bracketed names)
Both are under: /home/desktop/legend-development/.claude/worktrees/sci-adv439-20261204/disease-models/wwox/research/drug_repurposing/advisor_pilot_20261113/brainstorm_20261116/adv439_cumulative_synthesis_v2_sci_20261204/

Write your answer to `delegate_blind/OUTPUT_READER.md` in that folder (English, plain, compact). Order:
A. Before checking anything: in two or three sentences, what do you take to be the MAIN CHANGE this page reports, and what is the first thing it asks the reader to decide?
B. A table of every checkable statement of fact or number on the page (about 25 to 40 rows, one per statement): the statement, the key it cites, and a verdict: SUPPORTED (the cited lines say it), PARTLY (say part; state which part is not), NOT IN THE CITED LINES (cannot be checked from them), or CONTRADICTED (the cited lines say otherwise; quote the words). Quote the few words that decide the verdict.
C. Any statement that is stronger than the cited line allows, any number whose unit, species, sample or label (what the number counts) is missing or wrong, and any place where the page's wording could be read as a finding when the source calls it a prediction or a hypothesis.
D. Anything on the page that reads like treatment guidance, medication advice, a dose or amount of any drug, vector or compound, individual-level detail, or a request for a document, a PDF or a full text. Say "none found" if none.
E. The decision list ("What I need from you"): is each item a decision a non-specialist could act on, and does the page say what each choice would change? Say which are unclear.
Do not soften findings. If something is wrong, say so plainly. Use at most 12 tool calls.
