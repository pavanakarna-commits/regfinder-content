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
