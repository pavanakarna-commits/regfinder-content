# Pathway authoring notes (M2a)
One file per pathway. Each one has the author's reasoning, what was left out on purpose and why, and the points where the text alone doesn't settle the answer. They're written for the independent reviewer and for QA. They are **not** compiled into the pack.

Conventions: these follow the compiler on RegFinder `wip/m2a` (`pipeline/pathways.py`, SPEC-2 §5.2 "Format details") and its fixtures F01–F03. All 14 files pass `pathways.py check` against pack 14 with 0 errors.
- **Requirements point into the milestone they are for** (`[M_prev, R]`, `[R, M]`). **Limits follow** their milestone (`[M, L]`).
- **Decision alternatives are single nodes** listed only in `anyOf`, never in `edges`, and never sub-pathways.
- **Sub-pathway nodes** (`"pathway": "Pxx"`) carry no cites or summary; the compiler expands them (`S10/M1` …).
- **Training basis:** Part 61-only experience nodes are tagged `"basis": "61"`. Part 141 course nodes (Appendix B/C/D/F + 61.71(a)) are tagged `"141"`. Shared milestones carry no basis-specific numbers. P10, P18, P24 and P04 have both views; P26 inherits them.
- **startAt** entries carry chip labels and `holds`.
- **Path ""** cites a section's unlabelled intro block (61.195).
- **Table spans** (61.23(d)) use `occurrence`, counted row by row (compiler rule).
- **≤ 3 spans per node** (Lead's rule). Rule 4 (≤ 60%) per the compiler: paragraphs of ≤ 25 words are exempt, and every long-span case here is such a paragraph.
- Pack: 14 (eCFR Title 14 up to date as of 12/21/2026). Every span was checked by script: exact, unique (or `occurrence` given), 3–60 words. Summary numbers are grounded in spans of the node or its ancestors.


## Version 2
All 14 pathways are version 2 after the independent review (`pathways/reviews/R1.md`–`R4.md`). Each notes file ends with a "Version 2" section; where it contradicts earlier text (for example the rule-4 reasoning about short paragraphs, which are exempt), the Version 2 section wins. `authoring.review` records the review. The `check` block is still empty: QA hasn't checked these.

## Content revision v-next (2026-12-23)
15–20 routing questions per pathway, summaries trimmed to ≤ 150 words per view (some node summaries removed where the label says it all), the deferred QA minors, and P04 O1 optional. Twelve pathways have a new version and need QA re-sign; P03 and P27 changed questions only. Details: `pathways/reviews/RESPONSE.md`, "Content revision v-next". Where this contradicts a per-pathway notes file, this section and RESPONSE.md win.
