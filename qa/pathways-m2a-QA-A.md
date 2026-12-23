# QA-A: content sign-off, pathways v2: P26, P10, P18, P24, P04, P01, P02

- **QA:** studio QA (qa-engineer agent). I did not author or review these pathways.
- **Date:** 2026-12-23. **Pack:** 14 (`build/pack/corpus.sqlite`, `pack_version` 14, opened read-only with `mode=ro`).
- **Inputs:** `content/pathways-m2a` @ `8fc55d1`; reviews R1, R3 and RESPONSE.md; SPEC-2 §5 and §9 and `docs/PATHWAY-GOLD.md` from app `origin/wip/m2a` @ `fa604af`.
- **Lead decisions applied:** spans are limited to 1–3 per cite (not per node), and summaries may run to about 120 words. I did not fail anything on these.

## Verdicts

| Pathway | Verdict | Gating issues |
|---|---|---|
| P24 | **PASS** (signed in `check`) | none |
| P10 | **FAIL** | QA-P10-1 (MAJOR) |
| P18 | **FAIL** | QA-P18-1 (MAJOR) |
| P04 | **FAIL** | QA-P04-1 (BLOCKER), QA-P04-2 (BLOCKER) |
| P02 | **FAIL** | QA-P02-1 (BLOCKER), QA-P02-2 (BLOCKER) |
| P01 | **FAIL** | QA-P01-1 (BLOCKER) |
| P26 | **FAIL** | QA-P26-1 (MAJOR, mechanics), plus the P10/P18/P04 issues it inherits |

Severity uses the reviewers' scale: BLOCKER = wrong or misleading law (here, each one lets the reader think something prohibited is allowed). MAJOR = a deciding condition is missing. MINOR = not gating.

## Mechanics (all run on 2026-12-23)

| Check | Result |
|---|---|
| `pipeline/pathways.py check` (app `origin/wip/m2a` @ `fa604af`, temporary worktree, now removed) against pack 14 | **0 errors.** 14 pathways, 670 spans. The only warnings are "check.at missing" (13 after P24 was signed). |
| My own exact-substring check (a separate script; it reads `block`/`tbl` directly, not through the compiler) | All spans in the 7 pathways are exact substrings of a block with that path, and each occurs exactly once. **0 failures.** All cited keys are `active`. |
| Gold set (`PATHWAY-GOLD.md` v2) | For all 7 pathways, the "Expected graphs" sections match the files: version, node count, node ids, kinds, basis tags and cite list per node. All 42 positive rows (dev and held-out) have their must-cites visible in the stated view with the start chip applied, and their must-not-cites trimmed. Every start chip in the gold set exists in `startAt`. |
| Part 141 view on its own (my own expansion and view code) | P10, P18, P24, P04, P26: the Part 61 and Part 141 views are each acyclic and connected, every summary is grounded in its own view's ancestors, and every `startAt` id is present in both views. P01 and P02 have no basis tags, so there is a single view. |
| Fix proposals below | I applied all of them to a scratch copy and ran the compiler on it: **0 errors** (rules 2–4, 6, 7 and 10). My substring script also gives 0 failures. |

### QA-P26-1 (MAJOR, mechanics): in the compiled P26, the multiengine milestone `A` hangs off two *limits*, not off the commercial milestone
- The compiler's `_expand` gives `[["S24/R2","A"],["S24/L1","A"]]` and no `S24/M0 → A` edge. In the Part 141 view, `A`'s only predecessor is the second-class-medical limit.
- **Cause:** `_expand` takes the sub-pathway's exits from its leaves, and v2 gave P24's `M0` two outgoing limit edges (`M0→R2`, `M0→L1`). `M0` is therefore no longer a leaf, there is no non-limit leaf, and the code falls back to the limits. This contradicts SPEC-2 §5.2: "edges out of S1 leave from its last milestone (not its limits)". It also makes "Limit without an instrument rating" a prerequisite of adding multiengine.
- The compiler and the gold check both pass, so nothing catches it today. P26 is the only pathway affected (I checked every pathway that has a sub-pathway).
- **Fix (preferred, engineer):** in `pipeline/pathways.py` `_expand`, take the exits as the sub-pathway's last milestone(s): milestones with no outgoing edge to another milestone or requirement. Add a fixture test where the sub-pathway's last milestone has limits.
- **Stopgap (JSON, compiler-checked):** in `P26.json` `edges`, replace `["S24","A"]` with `["S24/M0","A"]`. The compiled result is `into A: [["S24/M0","A"]]`.

## Fix check of R1/R3 BLOCKERs and MAJORs, and the RESPONSE.md deviations

All R1 and R3 BLOCKER and MAJOR items for these 7 pathways are present in the JSON as specified. I judged each one on the law:

- **Correct as applied:** R1 P26-1 (Fix 1; P26-2 falls away with it), P10-1, P10-2, P18-1, P18-2, P24-1, P24-2, P24-3, P24-4. From R3: P01-M1, P01-M2, P01-M3, P02-M1, P02-M2, P04-B1, P04-M1, P04-M2.
- **Applied but still misleading:**
  - R3 **P01-B1**: see QA-P01-1.
  - R3 **P02-B1** and **P04-B2**: see QA-P02-1 and QA-P04-1.
  - R3 **P04-B3**, and the same wording in **P02-M1** (L8): see QA-P04-2 and QA-P02-2.

  In each case the reviewer's replacement text fixed the original error but left a new permissive gap.
- **RESPONSE.md "Adapted":**
  - (1) The P01 `E8→E10` display edge is acceptable. E10 is the CFI's own record (61.189(b)(2)), so the edge adds no prerequisite for the student.
  - (2) The P01 E4 wording is acceptable.
  - (3) The wider P04 F2 span is correct: 61.71(a) waives "applicable aeronautical experience, aeronautical knowledge, and areas of operation requirements", and the summary keeps "the knowledge tests are still required".
  - (4) Splitting P04 R5s out of R5 is correct on the law, including the retest exception in 61.183(i)(2).
- **RESPONSE.md declined MINORs** for these pathways: 61.129(i), the 141.67 flag, 61.183(b), P04 L6's (h)(1) and the F1→F2 edge. All are acceptable. None of them is permissive.
- **RESPONSE.md "applied beyond":** P18 R7/C2 as requirements and the App. C 4(b)(3) 40% span, P24 R2t, and the P02 L0 flag are all correct.
- **P26 multi-first order now in a flag on A, and PG-007:** the flag text is correct. Under 61.63(c), the add-on single-engine class needs an endorsement and a practical test, with no knowledge test and no minimum time. PG-007 matches the file.

## Issues and exact fixes

Every span below is an exact substring of the paragraph named and occurs there once (checked by script). The whole set passes `pathways.py check` against pack 14 with 0 errors.

### P04 and P02

**QA-P04-1 / QA-P02-1 (BLOCKER): the "attitude instrument training" node lets a new CFI (no CFII) think they may give the commercial or ATP instrument training.**
- 61.195(c) names "the instrument training required for commercial pilot and airline transport pilot certificates" as training that needs an instrument rating on the instructor certificate. 61.129(a)(3)(i) (10 h "including attitude instrument flying, partial panel skills, recovery from unusual flight attitudes…") is exactly that training.
- The chart doesn't say so:
  - L3 highlights only "instrument training for the issuance of an instrument rating" and says "and the other instrument training listed", but nothing is listed.
  - L9x (P04) and L3x (P02) say, with no scope, that training "solely by reference to the instruments needs only the category and class rating".
- A new CFI-ASE reading P04/P26 would conclude they can give a commercial student the 10 hours. 61.195(c) prohibits that. Gold PG-021 asks exactly this question.
- **Fix (P04 `L3`/`L9x`; P02 `L3`/`L3x`):**
  - L3: add a span to the existing cite `14 CFR 61.195` `(c)`: `the instrument training required for commercial pilot and airline transport pilot certificates`. Coverage is 53%.
  - L3 label: P04 "Limit: IR and commercial/ATP instrument training: CFII"; P02 "IR and commercial/ATP instrument training: CFII".
  - L3 summary: "Instrument training toward an instrument rating, and the instrument training required for commercial and airline transport pilot certificates, needs an instrument rating on the instructor certificate." P02 keeps the ending "; extra rules apply in a multiengine airplane."
  - L9x/L3x label: "Other attitude instrument training: CFI is enough".
  - L9x/L3x summary: "Other training on controlling an airplane solely by reference to the instruments needs only the category and class rating on the instructor certificate."

**QA-P04-2 (L6) / QA-P02-2 (L8) (BLOCKER): "or an approved enhanced course" reads as a stand-alone route.**
- 61.195(h)(2)(iii) is available only "After completing the flight training requirements in paragraph (h)(2)(i)(A) or (B)", which means the 200 hours. As written, a CFI with fewer than 200 hours who graduated from an enhanced qualification program would think they may train initial CFI applicants. That is prohibited. Gold PA-13 depends on this point.
- **Fix:**
  - Add the cite `14 CFR 61.195` `(h)(2)(iii)` with spans `After completing the flight training requirements` and `have graduated from an FAA-approved flight instructor enhanced qualification training program`.
  - Summary: "Flight training an initial instructor applicant needs 24 calendar months as an instructor and 200 hours of flight training given, or at least 5 practical-test applicants endorsed in the last 24 calendar months with 80% passing first time, or the 200 hours plus graduation from an approved enhanced qualification program." Every number is grounded.

### P01

**QA-P01-1 (BLOCKER): E5b leaves out the route training and the proficiency endorsement that 61.93(b)(2) makes conditions of the "no per-flight endorsement" exception.**
- (b)(2)(i): "The authorized instructor has given the student flight training in both directions over the route…".
- (b)(2)(ii): the instructor "has endorsed the student's logbook certifying that the student is proficient to make such flights".
- The current summary ("still need the solo cross-country endorsements, but not a new endorsement for each flight") would let a student who holds only the general solo cross-country endorsements fly repeated cross-countries to any airport within 50 nm without a per-flight endorsement.
- **Fix (`E5b`):**
  - Insert two cites after the `(b)(2)` cite: `14 CFR 61.93` `(b)(2)(i)` span `flight training in both directions over the route`, and `14 CFR 61.93` `(b)(2)(ii)` span `certifying that the student is proficient to make such flights`.
  - Summary: "Repeated solo cross-countries to one airport within 50 nautical miles need training over that route in both directions, an endorsement that the student is proficient for such flights, and the solo cross-country endorsements, but not a new endorsement for each flight."

### P10

**QA-P10-1 (MAJOR): Part 141 view, B7 leaves out the > 50 nm straight-line segment of the solo cross-country (App. B Section 5(a)(1)).**
- A flight that matches the summary (100 nm, three landings, short legs) does not meet the rule. R1 rated the same gap in the Part 61 node as MAJOR (P10-1), and it was fixed there (R1i) but not in the 141 view.
- **Fix (`B7`):**
  - Replace the `Section 5(a)(1)` spans with `100 nautical miles cross country flight with landings at a minimum of three points` and `straight-line distance of more than 50 nautical miles`. Coverage is ≤ 60%; the old first span is shortened so that coverage stays under the cap.
  - Summary: "The course includes 5 hours of solo flight, with a solo cross-country of 100 nautical miles landing at three points and one leg of more than 50 nautical miles in a straight line."

### P18

**QA-P18-1 (MAJOR): Part 141 view, C4 leaves out the 100 nm straight-line segment (App. C Section 4(c)(1)(ii)) and "performed under IFR" (4(c)(1)(i)).**
- A 250 nm cross-country with short legs does not meet the rule. R1 noted the 100 nm leg but deferred it only because of the 3-span-per-node limit, which the Lead has since relaxed.
- **Fix (`C4`):**
  - Add the cite `14 CFR Part 141, Appendix C to Part 141` `Section 4(c)(1)(i)` with span `is performed under IFR`.
  - Add a second span to the `Section 4(c)(1)(ii)` cite: `straight-line distance of 100 nautical miles`.
  - Summary: "The course includes a cross-country flown under IFR of at least 250 nautical miles along airways or ATC-directed routing, with one leg of at least 100 nautical miles in a straight line between airports, an instrument approach at each airport and 3 different kinds of approaches."

### P26
QA-P26-1 above. P26 also inherits QA-P10-1, QA-P18-1, QA-P04-1 and QA-P04-2 through S10, S18 and S04. Once those are fixed and the S24 exit is corrected, P26 needs a quick re-check only: node A and the flag are correct on the law, and the composition order is right.

## Independent spot-check (what I read and found correct)

For every node I read the full cited paragraph text in pack 14 (and the neighbouring paragraphs where a condition could sit), then compared the label, the summary and the numbers.

- **P24 (PASS):**
  - 61.123(a) and (h); 61.23(a)(3)(iii) (third class for the checkride) and (a)(2)(ii) (second class to use the certificate).
  - 61.129(a): 250/100/50, 100 PIC/50/50/10, 20 h training with 10 instrument (5 in a single-engine airplane), 10 h complex/turbine/TAA, the 2 h day and night cross-countries of more than 100 nm straight-line, 3 h within 2 calendar months, 10 h solo/PIC, the 300 nm cross-country with three points and a 250 nm straight-line leg, and 5 h night with 10 landings at a towered airport.
  - 61.133(b)(1) limitation.
  - App. D: 2(b), 3(a)(1), 4(a)(1) and 4(b)(1)(i)–(v), and 5(a), (a)(2) and (a)(3). Note that 5(a)(2) has no 300 nm total, so D6 is right not to claim one.
  - 61.71(a). Basis tags are correct, and L1 tagged `61` is right because App. D 2(b) makes the IR a prerequisite of the airplane course.
- **P10:** 61.83(a) and (c), 61.87(b), (b)(2), (c)(1) and (n), 61.93(c), 61.103, 61.105(a), 61.109(a)(1)–(5)(iii), 61.39(a)(1)(i), App. B 3(a)(1), 4(a)(1), 4(b)(1)(i)–(iv), 5(a) and (a)(2), 61.71(a), and the 61.110 flag text. Everything is correct except B7.
- **P18:** 61.65(a)(1), (3), (4), (6), (7) and (8), (d)(1), (d)(2), (d)(2)(i) and (d)(2)(ii)(A)–(C), (i) and (j) (with (h)(1) behind "Generally"), the (g) flag, App. C 2, 3(a)(1), 4(a)(1) and 4(b)(2)–(3), and 61.71(a). Everything is correct except C4.
- **P04:** 61.183(a), (c), (c)(1), (c)(2)(i), (d), (e), (f), (h), (i)(1)–(2) and (j); 61.23(a)(3)(ii)–(iii) and (b)(7); 61.187(a); 61.39(a)(6)(i); 61.191(a)–(b); 61.195(a), (b), (d)(1), (f) and (i); 61.189(a) and (c); App. F 3(a)(1) and 4(a)(1); 61.71(a). Everything is correct except L3/L9x and L6.
- **P02:** 61.195 intro, (a), (b), (d)(5)–(6), (e), (f), (g)(2), (h)(1)(i)–(ii) and (i). Everything is correct except L3/L3x and L8.
- **P01:** 61.87(b), (b)(2)(ii), (n), (o)(1), (o)(3) and (p)(4); 61.93(b)(1), (b)(1)(i), (b)(1)(v) and (c)(1)–(3); 61.95(a) and (b); 91.131(b)(2); 61.103(d) and (f)(2); 61.39(a)(6)(i) and (iii); 61.195(d)(1)–(3); 61.189(b). Everything is correct except E5b.

## MINOR (not gating; recommended)

- **P10 R0a:** "unless the pilot operates under BasicMed" sits in a zero-time pathway, but BasicMed needs a Part 67 medical held at some point after July 14, 2006 (61.23(c)(3)(i)(B)). Suggest an interpretation flag on R0a: "BasicMed needs an FAA medical certificate held at some point after July 14, 2006; a new student usually needs a medical certificate."
- **P10 R1d flag:** it leaves out that the certificate "will become invalid for use" if the night training isn't done within the 12 calendar months (61.110(b)(2)).
- **P24 D4:** it leaves out App. D 4(b)(1)(i) "Five hours of the 10 hours required on instrument training must be in a single engine airplane", which the Part 61 R5 has. A same-cite span is available.
- **P04 L6 / P02 L8:** "5 practical-test applicants" drops "for a pilot certificate or rating". Whether CFI applicants count is an open question (R3 Q7.1).
- **SPEC-2 §5.1 vs the gold set:** §5.1 says a start chip trims "every node that is an ancestor of the chosen milestone". Read literally, that would also trim the requirements that point into the chosen milestone, and PG-004, PG-006 and PG-040 would then fail. The gold set assumes those requirements are kept, and I evaluated it that way. The app doesn't implement chips yet (`origin/wip/m2a` Sources has no `startAt`). The Lead should fix the §5.1 wording before the engineer builds it.

## Sign-off
- `P24.json` `check` = `{"by": "studio QA", "at": "2026-12-23", "packVersion": 14, "cfiReviewed": false}`. Nothing else in any JSON was changed.
- P10, P18, P04, P02, P01 and P26 stay unsigned (amber "Needs re-check") until the fixes above land. Then they need a re-check of only the changed nodes, plus P26's S24 → A edge.
