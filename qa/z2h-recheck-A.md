# QA z2h-A re-check: P26 v8, P24 v8 and P18 v7

- **QA:** qa-engineer agent, reviewer A. Reviewer B read these three first (`qa/z2h-review-B.md` on `qa/z2h-B`). I wrote none of the content, but the K0 card uses text I proposed.
- **Date:** 2026-12-28. **Content commit:** `6b3bd2f` (`wip/zero-to-hero`), compared with `f34733c`. **Pack:** 21, read-only.
- **Severity:** as in `qa/z2h-review-A.md`. P1 blocks sign-off.

## Sign-off

| Pathway | Content commit | Decision | Reason |
|---|---|---|---|
| **P26 v8** | `6b3bd2f` | **FAIL** | R-1: the TSA card leaves out the waiting period, and it is the only TSA card shown from every later start |
| **P24 v8** | `6b3bd2f` | **PASS** | One P2 and one P3, neither blocking |
| **P18 v7** | `6b3bd2f` | **PASS** | One P2 and one P3, neither blocking |

A PASS covers that commit only. If P24 or P18 text changes, including with the fixes below, the changed cards need another look. `check` blocks are untouched.

## Mechanics

| Check | Result |
|---|---|
| Spans in the three files (172), own script | Each occurs exactly once in the cited paragraph |
| Compiler, all 35 pathways | 0 errors |
| Every section these three cite, pack against the eCFR of 12/22/2026 | All pack text is in the eCFR. Tables not compared |
| P26 walked from all six starts, Part 61 and 141 | A Python port of the app's layout code, run on the compiled graph. The app was not run |
| Fixes below, applied together to a scratch copy | 0 errors. P26 summary 200 words in both views (cap 200) |

## Findings

### P1

**R-1. K0 (in P10, shown in P26) leaves out the TSA waiting period.**
- 1552.51(e) lets the provider start only after "more than 30 days have elapsed since TSA acknowledged receipt" of the training event notice, or more than 5 business days if TSA confirms expedited processing (1552.51(f)).
- From "Student pilot", "Private", "Private + IR" and both commercial starts, G0b is hidden and K0 is the only TSA card. It says eligibility must be valid and TSA must be notified, then stops. The P18, P24 and P04 notes mention the wait, but notes on embedded pathways don't reach P26.
- **This gap was in my own proposed text for K0 (P10-2).** It matters more now that K0 serves four more starts. P10 from "Student pilot" has the same gap.
- Fix in P10 `K0`:
  - Label: `Not citizen, national or DoD endorsee: TSA valid, then wait`
  - Add 49 CFR 1552.51 (e): `if more than 30 days have elapsed since TSA acknowledged receipt`
  - Add 1552.51 (f)(1): `More than 5 business days have elapsed since TSA acknowledged receipt`
  - Add 1552.51 (f)(2): `the candidate is eligible for expedited processing`

### P2

**R-2. P26 S18: "or apply for both at once" is wrong for a Part 141 course.** Appendix C Section 2 requires the private certificate before the flight portion. Card C0 says so, but P26's summary doesn't. P18 alone is fine: its Part 141 summary includes C0's sentence.
- S18 summary: `Instrument rating: hold a private pilot certificate, or under Part 61 apply for both at once.`
- To stay at 200 words, A summary: `Add a multiengine class rating: authorized instructor's endorsement, practical test, no Part 61 minimum training time, and no extra knowledge test if you hold an airplane rating at that certificate level.`

**R-3. P26 K3: the ban on instructing is tagged "Optional".** The app shows "Optional" on the card, and VoiceOver reads "Optional. Requirement. Only if lapsed: no instructing until reinstated". The label already says when it applies.
- Remove `"optional": true` from K3.

**R-4. P24 R8n and D7 drop "with each landing involving a flight in the traffic pattern"** (61.129(a)(4)(ii); App. D 5(a)(3) says "with a traffic pattern"). P10 now keeps this. The 60% limit leaves no room for a longer highlight.
- R8n label: `Part 61: 5 h night VFR, towered pattern landings`
- D7 label: `Part 141: 5 h night VFR, towered pattern landings`
- Both summaries: `Including 5 hours of night VFR with 10 pattern takeoffs and landings at a towered airport.`

**R-5. P18 C2 gives 40 percent for training devices without the lower limit for basic ones** (App. C 4(b)(3): "cannot exceed 25 percent of the total training hour requirements permitted under this paragraph").
- Summary: `Simulator credit at most 50 percent of flight training hours, training devices 40 percent, less for a basic aviation training device.`
- Add to App. C 4(b)(3): `Credit for training in a basic aviation training device` and `cannot exceed 25 percent`

### P3

- **R-6. Part 141 order:** steps 6 and 7 show the tests before the course. In P18, put C0, C1, C4, C2 before R2. In P24, put D0, D2, D1, D4, D5, D6, D7 before R3. The Part 61 order doesn't change.
- **R-7. P24 X3 is missing from the "Commercial single-engine" start.** Some twins are pressurized and can exceed 25,000 ft. Add the P26 edge `["S24/X3","A"]`.
- **R-8. P26 K2 note:** the AC and 61.197(e) say "prior to the month of expiration", not "before it expired". Note: `FAA guidance (AC 61-65K, 30.4) says an unexpired older certificate renewed before its expiration month is replaced by one without an expiration date. With or without a date, you may instruct only if you meet the 24-month recent experience rule.`
- **R-9. TSA notes:** the app adds "Ask an examiner or FSDO" to every note. For TSA eligibility, the TSA is the right contact. Fix in the app build.

## Points checked on request

**1. Part 141 multiengine cards: the correction to 10 hours is right, and 55 hours is wrong.**
- Section 4(b) is the "Course for an additional airplane **category and** multiengine class rating". Its 4(b)(2) is the 55 hours.
- Section 4(k) is the "Course for an airplane additional multiengine **class** rating". 4(k)(2): "For the commercial pilot certificate, the course requires 10 hours of training".
- At this step the pilot already holds a commercial certificate with an airplane rating, so only the class is added.
- Section 3(c) splits the ground course the same way: 15 hours for a class rating, 20 for category and class.
- A2b matches (k)(2)(i) to (v). Its last item, "within 2 calendar months before the date of the practical test", differs from the 60 days in the private and commercial courses, and that is what the rule says.
- Two points left out, both acceptable: the commercial certificate must be held before the flight portion (Section 2; the step order shows it), and a school can get a shorter course approved (141.55(d), (e); the card reads stricter).

**2. Changed or declined proposals**

| Item | Ruling |
|---|---|
| X3, "can exceed 25,000 ft" | **Accept.** The rule covers what the aircraft can do, not the altitude flown, and "above 25,000 ft" could be read as the flight. "Whichever is lower" is highlighted, and the label reads slightly stricter without it |
| X1 and X2 from "Commercial single-engine" | **Accept.** In the full route they still appear once, in step 7. Add X3 (R-7) |
| ¶10.2 as evidence of ground training only | **Accept.** That is what ¶10.2 lists, and the note doesn't say the documents replace the instructor's endorsement |
| "Under Part 61" on the 250 hours | **Accept.** 61.129(b) and (b)(3)(ii) support both numbers in the note |
| New 61.193 card (P04 L10) | **Accept.** The label keeps "within your CFI ratings", and 61.193(c) is highlighted. L2, L3 and L6 carry the narrower limits. It does not suggest extra privileges |

**3. Dropping "at least 3 years" from K's summary: it doesn't mislead.** The sentence covers instructing privileges and doesn't claim to list every duty. K1 has the 3 years in its label and "at least 3 years" in its highlight.

**4. K0 and the TSA notes**
- K0 appears once from every start, in that start's first step: step 3 from "Nothing" and "Student pilot", then 6, 7, 8 and 9. Placement is right; content is R-1.
- The notes in P18, P24 and P04 are correct and mention the wait. They show only after the step is opened. A card in each would be better in a later version.
- **Acceptance criterion Z7 no longer holds:** "Private + IR" now shows 1552 citations through K0. That is right in law, so change the criterion, not the card.

**5. How the stages fit together**

| Start | Part 61 | Part 141 |
|---|---|---|
| Nothing | Steps 1 to 10, 104 cards | Steps 1 to 10, 106 cards |
| Student pilot | 3 to 10, 95 | 3 to 10, 97 |
| Private | 6 to 10, 66 | 6 to 10, 67 |
| Private + IR | 7 to 10, 55 | 7 to 10, 57 |
| Commercial single-engine | 8 to 10, 35 | 8 to 10, 39 |
| Commercial SEL + MEL | 9 and 10, 30 | 9 and 10, 32 |

- Step order is right from every start. No course card shows in the Part 61 view, and no "Part 61:" hour card in the Part 141 view.
- The practical test endorsement and the retest card are in every rating step where they apply, except that step 8 has no retest card. From "Commercial single-engine", the next one is in step 9. Acceptable: 61.49 isn't contradicted anywhere.
- Within steps 6 and 7 of the Part 141 view, the tests come before the course (R-6).

## Reviewer B's findings

B-1 to B-10 and B-12 to B-16 are fixed in these pathways, with the 55 hours corrected to 10. B-17 (notes don't reach P26) is still open and is part of why R-1 matters. B-18 and B-19 needed no change. B-20 (PDF length) is under "Not verified". B-11 concerns P01, which B is re-checking.

## Card by card

"OK" means every condition that matters is in the label, summary or highlight, and the span supports the label.

| P26 card | Rule read | Result |
|---|---|---|
| S10, S24 | none (labels) | OK |
| S18 | 61.65(a)(1), App. C Section 2 | **P2** (R-2) |
| S04 | 61.183(a), (c) | OK; "or appropriate privileges" kept |
| A, and its note | 61.63(c), 61.129(b) | OK; Part 61 scope, certificate level and proficiency kept |
| A2, A2b | App. I Sections 2, 3(c), 4(b), 4(k) | OK |
| A3 | 61.39(a)(6), (f) | OK; "if required by this part" kept |
| A1 | 61.31(c), (d)(2) | OK; solo, training, that aircraft kept |
| K | 61.197(a), (b) | OK |
| K1 | 61.189(b), (c) | OK |
| K2, and its note | 61.19(d), 61.197(e), AC ¶30.4 | OK; note P3 (R-8) |
| K4 | 61.56(a) to (g) | OK; exceptions, rated aircraft and the condition for skipping ground training kept |
| K3 | 61.197(c), (e), 61.199(a) | **P2** (R-3). Content OK; the additional-rating and military options are left out, which reads stricter |
| S10/K0 | 1552.7, 1552.31, 1552.51 | **P1** (R-1) |

| P24 card | Rule read | Result |
|---|---|---|
| M0, R1 | 61.123(a), (b), (h) | OK |
| R2t, R2 | 61.23(a)(2), (a)(3)(iii) | OK |
| R3g, R3, and its note | 61.125(a), 61.123(c), (d), 61.39(a)(1), AC ¶10.2 | OK |
| R4, R4b, R5, R5c | 61.129(a)(1) to (3), (i), (j) | OK; simulator credit left out (stricter) |
| R6, R7, R8 | 61.129(a)(3)(iii) to (v), (a)(4)(i) | OK; single-engine kept. Hawaii exception left out (stricter) |
| R8n | 61.129(a)(4)(ii) | **P2** (R-4) |
| R9e, R9 | 61.39(a)(6), 61.123(e), (g), 61.127(a) | OK |
| N6 | 61.49(a) | OK |
| X1, X2 | 61.31(e), (f) | OK; training, one-time endorsement, proficiency, PIC and exemptions kept |
| X3 | 61.31(g) | OK; both endorsements kept |
| X4 | 61.31(i) | OK |
| L1 | 61.133(b)(1) | OK |
| D0 | App. D Section 2 | OK; order P3 (R-6) |
| D1, D2, D4, D5, D6 | App. D 3(a)(1), 4(a)(1), 4(b)(1), 5(a) | OK; order P3 (R-6) |
| D7 | App. D 5(a)(3) | **P2** (R-4) |
| D3, and its note | 61.71(a) | OK |
| Notes on M0, R2t | 1552.7, 1552.31, 1552.51; 61.23(a)(3)(iii) | OK; contact P3 (R-9) |

| P18 card | Rule read | Result |
|---|---|---|
| M0, and its note | 61.65(a)(1); 1552.7, 1552.31, 1552.51 | OK; contact P3 (R-9) |
| R1, R2, and its note | 61.65(a)(3), (4), (7), 61.39(a)(1), AC ¶10.2 | OK |
| R3, and its note | 61.65(d)(1), (g) | OK |
| R4, R5, R5b | 61.65(d)(2) | OK; months run to the test, authorized instructor, filed IFR kept |
| R7 | 61.65(h) to (j) | OK; "generally" covers the Part 142 exception |
| R6e, R6 | 61.39(a)(6), 61.65(a)(6), (8) | OK |
| N6 | 61.49(a) | OK |
| C0, C1, C4 | App. C Sections 2, 3(a)(1), 4(a)(1), 4(c)(1) | OK; order P3 (R-6) |
| C2 | App. C 4(b) | **P2** (R-5) |
| C3, and its note | 61.71(a) | OK |

## Not verified

- **PDF length.** The full route is already at its 8-page cap. R-1 adds three highlights and could push it over; measure it before release.
- The app: rendering, VoiceOver and old builds. "Optional" and the note text come from reading the code.
- Whether TSA applies the waiting period to every kind of training event in practice.
- P10, P04, P01 and P09, apart from K0 and L10 as they appear in P26.
- No flight instructor has reviewed this.
