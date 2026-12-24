# Author's response to reviews R1–R4

- **Author:** studio (Claude, product-manager agent), who wrote the pathways. Not a reviewer, not QA.
- **Date:** 2026-12-23. **Pack:** 14 (eCFR Title 14, up to date as of 12/21/2026).
- **Result:** every pathway is now version 2. `authoring.review` = "independently reviewed (Claude), R1–R4, 2026-12-23". The `check` block is untouched (QA).
- **Verification:** `pipeline/pathways.py check` (origin/wip/m2a) on all 14 pathways against pack 14 gives **0 errors**. The only warnings are 14 × "check.at missing", which is expected until QA fills the field. My independent span check gives 489/489 source spans exact, unique (or with a correct `occurrence`) and 3–60 words.

## Summary

- **I disputed no BLOCKER or MAJOR on the law.** All 8 BLOCKERs and every MAJOR were applied with the reviewers' spans and wording. P26-1 uses R1 Fix 1, as the Lead directed.
- In 5 places the reviewer's exact text could not go in unchanged, because of a compiler rule or a grounding rule. Each adaptation keeps the reviewer's legal point. They are listed under "Adapted" below so that the reviewers can confirm them.
- I applied most MINORs. The ones I declined are listed with a reason. None of them is a disagreement on the law: they are deferrals or scope choices.

## Adapted (applied, but not word-for-word)

1. **P01-M2 (delete edge E1→E7; "E7 becomes a root").** The compiler's rule 5 requires a connected graph: "the graph isn't connected; unreachable: ['E7', 'E8']". I deleted E1→E7 as asked and connected E7/E8 through a new display edge, E8→E10. E10 is the CFI's record of test endorsements (61.189(b)(2): "the kind of test, the date, and the results"), so the edge doesn't imply any prerequisite for the student. The edge E7→E8 is display order only, as R3 says.
2. **P01-m1 (E4 summary "except as noted for repeated flights within 50 nm").** Rule 6 requires every number in a summary to be in a span of that node or its ancestors, and E4 doesn't highlight 61.93(b)(2). The summary therefore says "except for the repeated flights below", and the 50 nm stays on E5b, which has the 61.93(b)(2) span "within 50 nautical miles of the airport from which the flight originated".
3. **P04-m7 (F2).** The reviewer's summary says "treated as meeting the experience, knowledge-training and areas-of-operation requirements", but the reviewer's first span ("aeronautical knowledge, and areas of operation requirements") doesn't contain "experience". So that the summary claims nothing outside its spans, I widened the span to "applicable aeronautical experience, aeronautical knowledge, and areas of operation requirements" (61.71(a)). The compiler accepts it (rule 4).
4. **P04-m4 (spin demonstration on the checkride).** Adding two 61.183(i)(2) spans to R5 would give it 4 spans. I made them a separate requirement, R5s, so that each node stays within the authoring brief's 1–3 spans. The spans and the summary are the reviewer's.
5. **P29-m5 (Q8, under-40 first-class row, optional).** The compiler allows at most 3 spans per cite ("needs 1-3 spans"), so the four 61.23(d) table spans are split over two cites with the same key and path. R4 did the same for P12 D5b.

## MINORs not applied (with reason)

| Finding | Reason |
|---|---|
| R1 P24-10: 61.129(i) simulator credit | Optional per R1. Deferred to v3. |
| R1 141.67 examining authority flag | School-specific; R1 says "at most add a flag". Left out so the generic chart isn't cluttered. |
| R2 P27 M-5: 61.153(f), (g) on MA | Optional per R2; already implied by M4 (knowledge test). |
| R2 P27 M-7: 121.436(c) "operation requiring more than one pilot" in the M8c summary | Optional; the M8c span already highlights "requiring more than one pilot". |
| R2 P28 m-3: 61.159(b), 61.160(h), 61.35(a)(3)(iii)(B), 61.39(d)(2)–(3) | R2: "Add them in a later version if wanted." Deferred to v3. |
| R2 P29: 121.434(h)(4) 150-day extension | Mentioned in m-4 only as "not shown"; no fix proposed. Deferred. |
| R3 P04-m6: 61.183(b) English | Optional per R3. M0 already has 3 cites. |
| R3 P04-m8: 61.195(h)(1) ground training in P04 | Optional per R3; P02 L8g is the home of that topic. |
| R3 P04-m7 optional edge F1→F2 | Requirement-to-requirement edges aren't used anywhere else, and both already point into M0. |
| R4 P12-9: glider, balloon, sport pilot | P12 is airplane-focused in v1, as R4 accepts. |
| R4 P12-10: 61.3(c)(1) carry the certificate | Optional per R4. |
| R4 P13-6: decision restructure of N1/N3/N4/N5 | R4 finds the current shape acceptable. Restructuring would also need N2 folded into N1, because anyOf members can't have edges. Deferred to M2c, together with "alternatives as chains". |
| R4 P13-7: 61.56(f), (i) | Optional per R4. |
| R4 P19-5: I2 wording | Optional per R4. |

## MINORs applied beyond the replacement text (author's choice)

- **R1:** the knowledge-test authorization flag (AC 61-65J ¶10.2) is on P10 R1b, P18 R2 and P24 R3, as R1 suggests. The "after 60 days" 61.71(a) question is a flag on B4, C3 and D3, worded as ambiguous ("Read plainly … Ask an examiner"), as R1 suggests.
- **R1 P18-4:** R7 and C2 are now `requirement` nodes pointing into M0, because a credit cap applies on the way to the rating, not after it. C2 also gets the App. C 4(b)(3) 40 % training-device cap. That span is compiler-checked: "cannot exceed 40 percent of the total flight training hour requirements".
- **R1 P24-5 optional:** new P24 R2t, "Medical for the checkride in an aircraft": 61.23(a)(3) "Must hold at least a third-class medical certificate" and (a)(3)(iii) "When taking a practical test in an aircraft". This matches P04-B1, so both pathways answer the medical question the same way.
- **R3 P02-m5:** "Specialised limits (Category II and III, night vision goggles, simplified flight controls) are not shown here" is an interpretation flag on L0. The compiler has no free-text fixed line for this, and `notInCorpus` would be wrong, because those rules are in the corpus.

## Points for the reviewers and the Lead

- **Spans per node.** The authoring brief says 1–3 spans per node, but the compiler enforces 1–3 per *cite*. Several reviewer-specified nodes now have more than 3 spans:
  - P12: D1 (6), D8 (6), D2, D5b, D9b, D10, D11 (4 each);
  - P13: N6 and N7 (4 each);
  - P19: I1 (5), I5 (7);
  - P27: M2b (7), M1, M3r, M5a (5 each), M3b, M5a3, M5b, M8b (4 each);
  - P28: RA2 (9), F2 (6), RA, MA (4 each);
  - P29: Q3, Q8, Q9 (4 each).

  I kept them, because the extra spans carry the deciding words the reviewers asked for. If the 1–3-per-node rule is meant to be binding, the nodes should be split, which is a mechanical change. Decision for the Lead.
- **P26 multi-first order** now lives only in a flag on A. PG-007 has been changed to match (see docs/PATHWAY-GOLD.md on wip/m2a). Charting it properly needs decision alternatives as sub-pathways (R1 Fix 2), which is M2c.
- **Unverified sources the reviewers flagged themselves:**
  - R4 P12-2: the Williams 2018 interpretation was quoted from an index summary (faa.gov returned 403). The D4 flag sends the user to an examiner or FSDO, so the app states no conclusion from it.
  - R3 open question 7.3: whether the recommending instructor must meet 61.195(h) is "likely but unverified". Nothing in the pathways states it.

## Version 3: QA sign-off fixes (qa/pathways-m2a-QA-A.md, QA-B.md), 2026-12-23

QA failed eight pathways. All of QA's fixes were applied exactly as written, and those eight are now version 3 with an empty `check` block, so QA must re-sign them. The pathways QA signed at v2 (P03, P12, P19, P24, P27, P29) were not touched.

- **QA-P04-1 / QA-P02-1:** P04 L3/L9x and P02 L3/L3x. The 61.195(c) span now includes "the instrument training required for commercial pilot and airline transport pilot certificates", and the labels and summaries now limit L9x/L3x to "other" attitude-instrument training.
- **QA-P04-2 / QA-P02-2:** P04 L6 and P02 L8 add 61.195(h)(2)(iii), and the summary now says "the 200 hours plus graduation from an approved enhanced qualification program".
- **QA-P01-1:** P01 E5b adds 61.93(b)(2)(i) (route training in both directions) and (b)(2)(ii) (proficiency endorsement).
- **QA-P10-1:** P10 B7 adds the App. B 5(a)(1) segment of more than 50 nm straight-line.
- **QA-P18-1:** P18 C4 adds App. C 4(c)(1)(i) "is performed under IFR" and the 100 nm straight-line segment from 4(c)(1)(ii).
- **QA-P26-1:** QA's stopgap edge `["S24/M0","A"]` is in. The compiled P26 now has A's only predecessor as S24/M0, and the engineer is fixing `_expand` itself.
- **QA-B P13-1:** the P13 N7 summary keeps "(and type, if a type rating is required)".
- **QA-B P28-1:** the P28 RA2 summary has the 30-credit floor of 61.160(d).
- **QA-B P28-2:** the P28 RA4 span now covers the full 61.167(b)(1) list, and the summary covers the other operations it lists.
- **QA minors applied (unsigned pathways only):**
  - P10 R0a gets a new flag: BasicMed needs a medical certificate held after July 14, 2006.
  - The P10 R1d Alaska flag now says the certificate becomes invalid for use if the night training isn't finished in time.
  - P04 L6 and P02 L8 summaries now say "applicants for a pilot certificate or rating".
- **QA minors deferred to v3+ content work, because each would un-sign a passed pathway:**
  - P29 Q6, first class from age 60;
  - P12 D1, the span that says "pilot-in-command";
  - P19 I1/I6 wording;
  - P24 D4, the 5 h single-engine instrument requirement.

  I agree with all four, and none is permissive given the rest of the chart. They should be bundled into the next revision, which QA re-signs.
- **Not applied:** the P13 N6 note (61.57(a)(1) also covers aircraft certificated for more than one pilot). The summary can only claim what its spans show, so this needs a new span. Deferred along with the items above.

## Version 4: QA recheck 1 (qa/pathways-m2a-recheck1.md), 2026-12-23

QA's recheck 1 fixes were applied exactly as written. P01 and P13 are now version 4 with an empty `check` block. The other 12 pathways were not touched.

- **R1-P01-1:** P01 E3's 61.87(o)(3) spans are now "specific make and model aircraft to be flown for night solo flight" and "within the 90-day period preceding the date of the flight", and the summary has the 90-day limit.
- **P01 E8 (minor):** the summary now says the student "has shown satisfactory knowledge of the areas missed on the knowledge test".
- **R1-P13-1:** P13 N6 adds the span "or of an aircraft certificated for more than one pilot flight crewmember" and takes QA's new label and summary. This also covers the N6 note deferred in Version 3.
- **Not applied:** the non-gating P02/P04 L3 "type rating not limited to VFR" note. Both pathways are signed, so it is deferred to the next revision.

## Content revision v-next: routing questions, shorter summaries, deferred minors (2026-12-23)

Lead brief: 15–20 routing questions per pathway, summaries ≤ 150 words, the P04 optional node, and the deferred minor notes.

### Re-sign needed (version bumped, `check` block cleared)

| Pathway | New version | What changed (QA: re-read these nodes) |
|---|---|---|
| P01 | v5 | Summaries rewritten: E2, E3, E4, E5a, E5b, E6, E6b, E8. Summary removed: E1, E7, E9, E10. E3 adds 61.87(o)(2). |
| P02 | v4 | Rewritten: L2, L3, L3x, L4, L6, L8g, L8. Removed: L0, L1, L5, L7, L9. L3 (c) span now includes "a type rating not limited to VFR". |
| P04 | v4 | Rewritten: M0, R2b, R2, R4, R5s, R7, L3, L9x, L4, O1, F2. Removed: R1, R3, R5, R6, L1, L2, L5, L6, L7, L8, F1. L3 (c) span as in P02. O1 `"optional": true`. |
| P10 | v4 | Rewritten: M0, R0a–R0d, R1b–R1f, R1h, R1i, B1, B3–B7. Removed: R1a, R1g, B2, B8. No cite changes. |
| P12 | v3 | Rewritten: D1–D9, D9b, D11. Removed: D5b, D6b, D10. D1 (a)(1)(i) span is now the full paragraph "When exercising the pilot-in-command privileges of an airline transport pilot certificate;". |
| P13 | v5 | Rewritten: N1–N7 (shorter wording, same conditions). No cite changes. |
| P18 | v4 | Rewritten: M0, R2–R5, R5b, R7, C0–C4. Removed: R1, R6. No cite changes. |
| P19 | v3 | Rewritten: I1, I6, I2–I5. I1 adds the (c)(1) span "as appropriate, for the instrument rating privileges to be maintained". I6 adds 91.109(c)(2) and (c)(3). |
| P24 | v3 | Rewritten: R2t, R2, R4, R4b, R5, R5c, R6–R8, R8n, L1, D0, D1, D3–D7. Removed: R1, R3, R3g, R9, D2. D4 adds the App. D 4(b)(1)(i) span "Five hours of the 10 hours required on instrument training must be in a single engine airplane". |
| P26 | v4 | Its own file changes only in questions. It embeds P04, P10, P18 and P24, so the compiled chart changes: S04/L3 span, S04/O1 optional, and the headline summaries of S10/M0, S18/M0, S04/M0 and S04/O1. *(Corrected after RS-A note 4: S10/M1 and S24/M0 were listed here by mistake; they didn't change.)* |
| P28 | v4 | Rewritten: R1, R2, R3, F1–F3, RA, RA2–RA4, MA. Removed: M0. No cite changes. |
| P29 | v3 | Rewritten: Q1–Q9. Q6 adds 61.23(a)(1)(iii) "if the pilot has reached his or her 60th birthday", and its summary says first class from the 60th birthday. |

**Questions only (version and `check` kept):** P03 and P27. Routing questions aren't regulatory content.

### Summaries (≤ 150 words per training-basis view, as the app composes them)

Word counts are now: P01 150, P02 150, P03 96, P04 126/149 (Part 61/Part 141 view), P10 148/148, P12 148, P13 147, P18 108/102, P19 148, P24 145/135, P26 77, P27 113, P28 120/149, P29 147.

- **How:** I shortened every sentence and kept the deciding conditions QA asked for (E3's 90 days, E5b's route training and proficiency endorsement, E8's satisfactory knowledge, N6's multi-pilot trigger and type, L3/L9x's scope, the L8 "200 hours plus EQP" reading).
- **Removed summaries:** where the label already says the whole point (for example "8 h of flight training per 24 h", "No self-endorsements", "Hold a private pilot certificate"), I removed the summary sentence instead of shortening it. The node still shows its label and its highlighted paragraph, so nothing claims to be complete when it isn't. This is allowed: a summary is 0–1 sentences per node.
- **P12 D8 (BasicMed):** the summary now names the kinds of limit ("aircraft, passenger, altitude, speed and country limits"). The numbers stay in the highlight.
- **Grounding:** every number left in a summary is in a span of its node or an ancestor (the compiler checks this per view). No summary claims more than its spans.
- **Sub-pathway summaries:** not needed. P26 is 77 words with headline sentences only.

### Deferred minors applied
- **P29 Q6:** first class from the 60th birthday (QA-B rec. 1).
- **P12 D1:** pilot-in-command span (QA-B rec. 2).
- **P19 I1:** the category of the instrument privileges kept. **P19 I6:** the safety pilot's vision and dual controls (QA-B rec. 4). The I6 summary says "dual controls" and "adequate vision" without the throwover-wheel and competent-observer alternatives. That's the restrictive direction; both are in the highlighted paragraphs.
- **P24 D4:** 5 of the 10 instrument hours in a single-engine airplane (QA-A minor).
- **P02/P04 L3:** "a type rating not limited to VFR" (recheck 1, non-gating).
- **P01 E3:** 61.87(o)(2) night navigation training (recheck 1 addendum).

### Optional node
P04 `O1` is `"optional": true`; the compiler supports it on any node (SPEC-2 §5.2). In P26 it compiles to `S04/O1` with the optional eyebrow.

### Routing questions
- **Counts:** P01 18, P02 17, P03 15, P04 19, P10 17, P12 17, P13 15, P18 16, P19 15, P24 16, P26 20, P27 15, P28 16, P29 15.
- **Held-out copy check** (script; gte-small cosine, token Jaccard, character ratio against all held-out PATHWAY-GOLD rows):
  - 0 pairs at cosine ≥ 0.95, Jaccard ≥ 0.5 or ratio ≥ 0.7.
  - The closest pair is P26 "full path from student pilot to flight instructor with commercial single and multi engine" vs PG-006, at cosine 0.939.
  - The old P12 question "do I need a medical to be a CFI" was a near-copy (0.971) of held-out PG-036, so I replaced it.
- **Dev rows:** I didn't copy any dev row word for word. A few questions paraphrase dev rows, which the brief allows.
- **Measured routing** (scratch copy of pack 14, `embed_into` + `calibrate()` from wip/m2a; I tuned on dev rows and the v1 dev split only, and scored held-out once at the end):
  - `calibrate()` now picks threshold 0.8821, margin 0. Result: dev 56/56 (was 46/56), held-out 18/28 (was 13/28), negatives 29/30 (unchanged), v1 off-topic dev 19/198 (at the cap).
  - **But v1 off-topic held-out is 18/88 (was 10/88).** The calibrator lowers the threshold and drops the margin until the dev cap is full, and that doesn't carry over to held-out.
  - At equal settings the new questions beat the old ones on every measure. At 0.8768/0.012 (the M2a values): dev 53 vs 46, held-out 16 vs 13, v1 dev 13 vs 19, v1 held-out 15 vs 10. At 0.89/0.012: dev 53 vs 43, held-out 14 vs 10, v1 dev 7 vs 11, v1 held-out 9 vs 9.
  - **For the Lead/engineer:** a tighter v1 cap (for example 5%) or a fixed minimum margin would keep most of the gain without the held-out off-topic rise. That's a calibration choice, not content. I didn't change any content after seeing held-out scores.

### Mechanics
- `pipeline/pathways.py check` (wip/m2a, against pack 14): **0 errors**, 14 pathways, 696 spans. The only warnings are 12 × "check.at missing", one for each re-sign pathway.
- Independent span check (no pipeline code): **508/508 source spans OK**. Each one is an exact substring, unique, 3–60 words, 1–3 spans per cite, an active key, and within the 60% cap.
- Gold doc: on wip/m2a, the expected-graph headers are regenerated and the three new cites and the optional node are added. Must-cites are unchanged, and `extract_pathway_gold.py` regenerates an identical fixture.

## Re-sign fixes (qa/pathways-m2a-resign-RS-A.md, RS-B.md), 2026-12-23

QA signed P02, P04, P10, P13, P18 and P29 in this round; I didn't touch them. I applied QA's fixes word for word on the failing pathways. The failing pathways get a new version with an empty `check` block, and so does P26.

| Pathway | Version | Fix |
|---|---|---|
| P01 | v6 | **RS-A-P01-1:** the E3 summary is now "…night training at, and navigation near, the solo airport…", and the (o)(1) cite adds the span "at the airport where the solo flight will be conducted". |
| P12 | v4 | **RS-B-P12-1:** D8 says "a valid U.S. driver's license". **Rec. 1:** D11 says "condition or treatment". |
| P19 | v4 | **RS-B-P19-1:** I4 reads "in a category-appropriate aircraft, full flight simulator or flight training device". |
| P24 | v4 | **RS-B-P24-1:** R5c reads "10 hours of training in…". **RS-B-P24-2:** R8 and D6 add the span "with an authorized instructor on board", and their summaries say "performing PIC duties with an instructor". **RS-A note 1 / RS-B rec. 3 (part):** D4 says "within 60 days before the test". |
| P28 | v5 | **RS-B-P28-1:** RA2 reads "graduates of an authorized school", and the (c)(1) cite adds the span "issued a letter of authorization by the Administrator". **Rec. 4:** R3 says "after the program". |
| P26 | v5 | No change to the file. It embeds P24, so the compiled S24/R5c, S24/R8, S24/D6 and S24/D4 change. It needs re-sign. |

**Non-gating notes not applied:**
- **RS-B rec. 3, P24 R7** ("in a single-engine airplane"): the Part 61 view is at 150 words after the gating fixes. Adding 4 words would mean trimming another sentence, and I won't do that at the cost of a qualifier. Deferred to the next revision.
- **The other notes** (RS-A 1–3; RS-B 2, 5 and 6) concern signed pathways. Left as is, as directed.

**Rule adopted:** when I shorten a summary, I never drop a qualifier. That covers who, where, "only", "authorized", "U.S.", "training", "with an instructor", and time limits.

**Summaries:** P01 150, P12 150, P19 150, P24 150/141 (Part 61/Part 141), P28 123/149, P26 76.

**Mechanics:**
- `pipeline/pathways.py check` (app wip/m2a `2d9e9de`, pack 14): **0 errors**, 702 spans. The only warnings are "check.at missing" on P01, P12, P19, P24, P26 and P28.
- Independent span check: **512/512 source spans OK**.
- Gold: the cite lists are unchanged. Only spans were added inside existing cites. On wip/m2a, only the P01, P12, P19, P24, P26 and P28 version headers changed, including the PG-001 (P26) header; the expected-graph cite lists were already correct. *(Corrected after re-sign 2 note N8: an earlier version of this line said the PG-001 expected graph was "regenerated".)*

## Re-sign 2 fixes (qa/pathways-m2a-resign2.md), 2026-12-23

**Lead decision:** the summary cap is now **200 words per pathway view** (it was 150). The app collapses the summary to 2 lines, and the 150 cap was what caused the dropped qualifiers. The P26 PDF must stay at 4 pages or fewer, which the engineer checks (A10.1). The cap is recorded in SPEC-2 §5.1 on wip/m2a.

I edited only the nodes the Lead listed. QA's room-making edits (P12 D1, P19 I1b, P24 R4b, R5c, R6 and D5) are **not** applied, because the 200 cap makes them unnecessary.

**Nodes edited (summaries only; no span, cite, label or edge changes). QA should re-check exactly these:**

| Pathway | Version | Node | New summary |
|---|---|---|---|
| P12 | v5 | D9 | "Course every 24 calendar months, a State-licensed physician exam every 48 calendar months; a medical held after July 14, 2006." (RS2-P12-1; the words are from the existing (c)(3)(i)(D) span) |
| P19 | v5 | I6 | "…catch up in a training device, or in simulated instrument flight with dual controls and a safety pilot…" (RS2-P19-1) |
| P19 | v5 | I5 | "Given by an examiner, an authorized instructor, certain company check pilots, military check pilots for service members, or others the FAA approves." (N3) |
| P24 | v5 | R7 | "3 hours of dual test prep in a single-engine airplane within 2 calendar months." (RS2-P24-1) |
| P24 | v5 | D4 | "…and 3 hours prep in a single-engine airplane within 60 days before the test." (RS2-P24-1) |
| P24 | v5 | R8 | "10 hours solo, or performing PIC duties with an authorized instructor on board, including…" (N1) |
| P24 | v5 | D6 | "10 hours solo, or performing PIC duties with an authorized instructor on board, including…" (N1) |
| P28 | v6 | RA | "Restricted ATP: age 21; U.S. military pilots at 750 hours, anyone at 1,500 with 200 cross-country." (RS2-P28-1) |
| P26 | v6 | (none) | Inherits S24/R7, S24/D4, S24/R8 and S24/D6. The headline summary is unchanged. |

All five pathways have a new version and an empty `check` block. Nothing else changed in any file.

**Summary words per view (cap 200):** P12 155, P19 155, P24 157/148 (Part 61/Part 141), P28 124/150, P26 76.

**Mechanics:**
- `pipeline/pathways.py check` (app wip/m2a `21131c8`, pack 14): **0 errors**, 702 spans. The only warnings are 5 × "check.at missing", one each for P12, P19, P24, P26 and P28.
- Independent span check: **512/512 OK**.

**Gold:** on wip/m2a, only the five version headers changed. The PATHWAY-GOLD.md sentence about the PG-001/PG-002 snapshot is reworded (N8). No span-text snapshot exists in the repo: the check is the expected graph (node ids, kinds, cites, flags) against the compiled files.

## Re-sign 3 fix (RS3-P19-1), 2026-12-23

The only edit is the **P19 `I5`** summary, which now reads exactly as the Lead gave it: "Given by an examiner, an authorized instructor, certain company check pilots, U.S. military check pilots for U.S. service members, or others the FAA approves."
- P19 is now **v6** with an empty `check` block. QA re-checks I5 only.
- Nothing else changed in any file. No spans or cites changed.
- P19's summary is 157 words (cap 200).
- `pipeline/pathways.py check`: 0 errors, 702 spans. The only warning is "check.at missing" on P19.
- Independent span check: 512/512 OK.
