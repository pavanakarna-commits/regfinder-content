# QA z2h-A final check: P18, P24 and P26 on two branches

- **QA:** qa-engineer agent, reviewer A. I wrote none of the pathway files, but some fixes use text I proposed (R-1 to R-9 in `qa/z2h-recheck-A.md`). I checked that text against the rules again.
- **Date:** 2026-12-28. **Pack:** 21, read-only.
- **Severity:** as in `qa/z2h-review-A.md`. Only a P0 or P1 fails a pathway.

## Sign-off

| Branch | Pathway | Content commit | Compared with | Decision |
|---|---|---|---|---|
| `wip/live-corrections` | **P18 v6** | `8136c4e` | `8d86354` | **PASS** |
| `wip/live-corrections` | **P24 v7** | `8136c4e` | `8d86354` | **PASS** |
| `wip/live-corrections` | **P26 v7** | `8136c4e` | `8d86354` | **PASS** |
| `wip/zero-to-hero` | **P18 v8** | `d8c73b3` | `6b3bd2f` | **PASS** |
| `wip/zero-to-hero` | **P24 v9** | `d8c73b3` | `6b3bd2f` | **PASS** |
| `wip/zero-to-hero` | **P26 v9** | `d8c73b3` | `6b3bd2f` | **PASS** |

No P0 or P1. Two P2s and two P3s are below. A PASS covers that commit only: if a card changes, including with the text below, that card needs another look. `check` blocks are untouched.

P26 v9 shows cards from P10 and P04. This PASS covers P26's own text and the K0 card, not the rest of those two, which are reviewer B's.

## Mechanics

| Check | `8136c4e` | `d8c73b3` |
|---|---|---|
| Highlights in P18, P24, P26 and P10, own script: each occurs exactly once in its paragraph | 169, no failures | 327, no failures |
| Sections those four cite, pack against the eCFR of 12/22/2026 (tables not compared) | No mismatches | No mismatches |
| Compiler, all 35 pathways | 0 errors | 0 errors |
| P26 summary, both training views (cap 200 words) | 115 | 200 |
| Nodes, edges, order, start points in P18, P24, P26 | Unchanged, as claimed | Course cards moved in P18 and P24; one edge added in P26 |

I walked P26 from all six starts in both training views with a Python port of the app's layout code. The app was not run.

## 1. Live corrections (`8136c4e`)

### P26 step A: can a Part 61 reader take the hours as theirs?

**Not from the summary.** It says "no Part 61 minimum training time" first, then puts the hours in brackets that open with "a Part 141 course". 61.63(c)(3) is highlighted too.

**The card is weaker (F-1).** Its label doesn't mention Part 141, and the highlight "the course requires 10 hours of training" names Part 141 only in its citation. The mistake would make a Part 61 reader expect more training than the rule requires, never less. So it is a P2.

The hours are right. Appendix I 3(c) gives 15 hours of ground training for a class rating alone (20 is for category and class). 4(k)(2) gives 10 hours of flight training for adding only the multiengine class to a commercial certificate.

### Changed cards

| Card | Checked against | Result |
|---|---|---|
| P18 R6 | 61.65(a)(6), (a)(8); 61.39(a)(6), (f) | Correct. The exception for some foreign license holders, 61.39(f)(1), isn't shown here or on P24 R9 and P26 A, which is stricter than the rule |
| P18 C2 | App. C 4(b)(1)-(4) | 50, 40 and 25 percent are correct. The combined limit is missing: F-2 |
| P18 R2 and P24 R3 notes | AC 61-65K, 10.2 | Correct. "Evidence of ground training" is what the AC says, and "appropriate to the certificate or rating sought" is kept |
| P24 R3 | 61.123(c), (c)(1), (c)(2), (d) | Correct |
| P24 R6, D5 | 61.129(a)(3)(iii), (iv); App. D 4(b)(1)(iii), (iv) | Correct: single-engine, both flights |
| P24 R8, D6 | 61.129(a)(4), (a)(4)(i); App. D 5(a), 5(a)(2) | Correct: single-engine applies to solo and to PIC duties. The shorter Hawaii leg isn't shown, which is stricter than the rule |
| P24 R8n, D7 | 61.129(a)(4)(ii); App. D 5(a)(3) | Correct |
| P24 R9 | 61.123(e), (e)(2), (g); 61.127(a); 61.39(a)(6) | Correct |
| P26 S18 | 61.65(a)(1); App. C Section 2 | Correct: applying for both at once is limited to Part 61 |
| P26 S04 | 61.183(a), (c) | Correct |
| P26 A | 61.63(c)(1)-(4); 61.39(a)(6); App. I 3(c), 4(k)(2) | Correct. The knowledge test condition is kept |
| P26 A note | 61.129(b), (b)(3)(ii); 61.63(c) | Correct. The remark about the chart is gone |

This branch still has no TSA card or note, and its Part 141 course cards still come after the tests. Both are as on main and outside a text-only correction. `wip/zero-to-hero` fixes both.

## 2. Zero to hero (`d8c73b3`)

### My R-items as applied

| Item | Result |
|---|---|
| **R-1** K0 waiting period | **Fixed**, see below |
| R-2 P26 S18, A summary | Applied as proposed. Correct, 200 words |
| R-3 P26 K3 | No longer optional. 61.197(c) bars instructing, so that is right |
| R-4 P24 R8n, D7 | Applied. Correct |
| R-5 P18 C2 | Applied, but **my text was incomplete**: F-2 |
| R-6 Course cards before the tests | Applied in P18 and P24. The order holds in all six starts |
| R-7 Edge from P24 X3 to A | Applied. X3 now shows from "Commercial single-engine" |
| R-8 P26 K2 note | Applied. Matches 61.197(e) and AC 61-65K, 30.4 |
| R-9 P18, P24 TSA note | Applied. "Ask TSA first" is sound: TSA issues the determination (1552.31(c)) |

### K0 in P26

- The label is now `Not citizen, national or DoD endorsee: TSA valid, wait over`. The author changed my "then wait" to "wait over". That is better, because it states a condition to meet.
- It keeps every earlier highlight and adds 1552.51(e), (f)(1) and (f)(2). The 5-day wait is highlighted together with its condition, "eligible for expedited processing".
- It appears once from every start, first in that start's first step, in both views. The exception is "Nothing", where it comes under First solo and the "Before training" step covers TSA first.
- It isn't tagged optional, and the label says who it applies to.

P10's N5 (Class B airport) moved to First solo. In P26 it shows there from "Nothing" and "Student pilot". That fits 61.95(b): "to, from, or at".

## Findings

### P2

**F-1. P26 step A, live only: the card doesn't say the hours are Part 141 only.**
- A label: `Add multiengine as a class rating (hours: Part 141 only)`
- 56 characters. The start button "Commercial single-engine" has its own label, so it doesn't change.
- `wip/zero-to-hero` doesn't need this. Its hours are on A2 and A2b, which show only in the Part 141 view.

**F-2. P18 C2, both branches: the 50 and 40 percent limits read as if they could be added together.** App. C 4(b)(4) caps full simulators, flight training devices and aviation training devices used in combination at 50 percent. The gap is on main today, and I missed it when I wrote R-5. It is a P2 because the course's own FAA-approved syllabus sets the credit.
- Summary: `Simulator credit at most 50 percent of flight training hours, training devices 40 percent, and 50 percent combined; less for a basic aviation training device.`
- Add App. C Section 4(b)(4): `if used in combination, cannot exceed 50 percent`

### P3

**F-3. P26 K0, zero to hero: nothing says the TSA notice can come up again for later ratings.** 1552.51(a) requires notice of "all proposed and actual flight training events". The P18 and P24 notes cover this but don't reach P26.
- Add a P26 note on `S10/K0`: `The training provider must notify TSA of each flight training event, and the waiting period runs from TSA's acknowledgment of that notice (49 CFR 1552.51). Ask whether your next rating needs a new notice.`

**F-4. P26 step A, live only: "at least" 15 and 10 hours.** A school can get a shorter course approved (141.55(d), (e)). The text is stricter than the rule, so no change is needed.

F-1 and F-2 were compiled together on a copy of `8136c4e`, F-2 and F-3 on a copy of `d8c73b3`: 0 errors, and P26's summary word counts don't change.

## Not verified

- **The app itself.** No build or simulator was run, so rendering, VoiceOver and older app versions are unchecked.
- **PDF length.** The author estimates 5 pages on the live branch for "Nothing" and "Student pilot" in the Part 141 view. On zero to hero the estimate is 8, the cap, for the full route and for "Student pilot" in the Part 141 view. I haven't measured either.
- **How TSA applies the waiting period in practice**, and whether one notice can cover several ratings.
- **A flight instructor's review.** This check compares text with the rules only.

# Final: `b3f465d` (live corrections) and `4aebb2c` (zero to hero)

Compared with `8136c4e` and `d8c73b3`. This section replaces the sign-off table above. I read F-1 to F-3 against the rules again, as they now stand in the files.

| Branch | Pathway | Content commit | Decision |
|---|---|---|---|
| `wip/live-corrections` | **P18 v7** | `b3f465d` | **PASS** |
| `wip/live-corrections` | **P24 v7** | `b3f465d` | **PASS**, file identical to `8136c4e` |
| `wip/live-corrections` | **P26 v8** | `b3f465d` | **PASS** |
| `wip/live-corrections` | **P10 v8, card R0a only** | `b3f465d` | **PASS** for that card. The rest of P10 is reviewer B's |
| `wip/zero-to-hero` | **P18 v9** | `4aebb2c` | **PASS** |
| `wip/zero-to-hero` | **P24 v9** | `4aebb2c` | **PASS**, file identical to `d8c73b3` |
| `wip/zero-to-hero` | **P26 v10** | `4aebb2c` | **PASS** on the text. Its PDF is over the page cap: F-8 |

No P0 or P1. As before, a P26 PASS covers P26's own text and the cards named here, not all of P10 and P04.

**Publish P12 with the live branch (F-5).** P10's new note sends readers to the medical pathway for conditions that P12 doesn't show yet at `b3f465d`.

## What changed

In P18, P24 and P26 I found nothing I didn't ask for, apart from version numbers.

| Change | Result |
|---|---|
| P26 A label, live (F-1) | As proposed. All 10 walks that include step A show it, and nothing else in the 12 walks changed. The start button keeps its own label |
| P18 C2, both branches (F-2) | As proposed. 50, 40, 25 and 50 combined match App. C 4(b)(2)-(4). One condition is still missing: F-6 |
| P26 note on `S10/K0`, zero to hero (F-3) | As proposed. It compiles onto K0, the card that shows from every start |
| P10 R0h in P26, zero to hero | Highlights match 61.23(c)(3)(i)(E), (ii)-(iv) and 68.9(a). Shows under First solo from "Nothing" and "Student pilot". Its new note doesn't reach P26, but the highlights carry the conditions |
| P10 N4 in P26, zero to hero | The added highlight matches 61.93(b)(2)(i). Shows under Solo cross-country from the same two starts |

| Check | `b3f465d` | `4aebb2c` |
|---|---|---|
| Highlights in P18, P24, P26 and P10, each exactly once | 182, no failures | 336, no failures |
| Sections they cite, now with Part 68, against the eCFR of 12/22/2026 (tables not compared) | No mismatches | No mismatches |
| Compiler, all 35 pathways | 0 errors | 0 errors |
| P26 summary words, both views (cap 200) | 115 | 200 |
| P18 summary words, Part 61 / Part 141 | 108 / 113 | 108 / 113 |

## P10 R0a on the live branch

Read against all of 61.23(c)(3) and 68.9, without looking at reviewer B's notes on it.

| Rule | Card |
|---|---|
| 61.23(c)(3)(i)(A), 61.113(i): valid license, and its medical restrictions | License in the note. Restrictions not shown |
| (i)(B): a medical held after July 14, 2006 | In the note, correct |
| (i)(C), (D): course within 24 calendar months, exam within 48 | In the note, without the periods: F-7 |
| (i)(E): physician's care for a diagnosed condition that may affect flying | Note and highlight, correct |
| (ii)(C), (iii), (iv): last medical, last special issuance, last application | Summary and highlights, correct. "Last" applies to all three, as "most recent" does in the rule |
| 68.9(a): special issuance first for listed conditions | Note and highlights, correct. "Some" is right, because the rule lists specific diagnoses |
| 68.9(b): heart conditions, no mandatory wait | Not shown. Stricter than the rule |
| 68.9(c), (d): mental health and neurological conditions can rule BasicMed out | **Not shown: F-7** |

The card never says a driver's license is enough, and nothing in it is wrong.

## Findings for a later version

**F-5 (P2, both branches). "See the medical pathway" points to a chart without the special issuance conditions.** P12 is v6 on both commits and doesn't cite 68.9. P12 v9 on `wip/live-corrections-audit` (`3d1888a`) adds card D9c, which does. I haven't reviewed P12 v9.
- Publish the reviewed P12 together with P10. No P10 text change is needed.

**F-6 (P2, both branches, also on main). P18 C2 leaves out "whichever is less".** App. C 4(b)(2)-(4) take the percentages from the course's hours or the appendix's hours, whichever is less. In a course longer than 35 hours, a reader would work out too much credit. I missed this when I wrote R-5 and F-2. It is a P2 for the same reason as F-2: the school's approved syllabus sets the credit.
- Summary: `Of the course's flight hours or the rule's minimum, whichever is less: simulator credit at most 50 percent, training devices 40 percent, and 50 percent combined; less for a basic aviation training device.`
- Replace the 4(b)(2) highlight: `cannot exceed 50 percent of the total flight training hour requirements of the course or of this section, whichever is less`

**F-7 (P2, both branches). The BasicMed notes leave out 68.9(c)(1) and (d)(1).** With a diagnosed mental health or neurological condition, BasicMed isn't available if the person's medical specialist judges it unsafe, or if the driver's license was revoked because of it. The live note also gives no periods for the course and exam. It is a P2 because the card already warns about these conditions and doesn't say anyone qualifies.
- Live, P10 R0a note: `BasicMed needs an FAA medical certificate held at some point after July 14, 2006, so a new student usually needs a medical certificate. It also needs a valid U.S. driver's license, a course every 24 calendar months and a physician exam every 48. Some mental health, neurological or heart conditions need a completed special issuance first, and a diagnosed mental health or neurological condition can rule BasicMed out (14 CFR 68.9). Any diagnosed condition that may affect flying needs a physician's care. See the medical pathway.`
- Zero to hero, P10 R0h note: `BasicMed is ruled out if the last medical was suspended or revoked, or the last special issuance withdrawn or application denied. Some mental health, neurological or heart conditions need a completed special issuance first, and a diagnosed mental health or neurological condition can rule BasicMed out (14 CFR 68.9). Any diagnosed condition that may affect flying needs a physician's care. See the medical pathway.`

**F-8 (P2, zero to hero only, not legal text). The full-route PDF is an estimated 9 pages in the Part 141 view, over the 8-page cap.** This is the author's estimate. The author says my F-3 note or the new BasicMed highlights would each cause it alone, so removing one isn't enough. Settle it before that branch ships. I wouldn't cut the BasicMed conditions to save a page.

F-6 and F-7 were compiled together on a copy of each commit: 0 errors.

## Still not verified

Everything under "Not verified" above still applies: no build or simulator, PDF lengths not measured, no flight instructor's review.

# P10 live: `8bc611e`

| Pathway | Content commit | Decision |
|---|---|---|
| **P10 v9**, whole chart, live branch | `8bc611e` | **PASS** |
| **P26 v8**, live branch, now showing P10 v9 | `8bc611e` | **PASS** |

No P0 or P1. This replaces my "P10 v8, card R0a only" PASS at `b3f465d`.

**Correction to that PASS.** Reviewer B was right to fail R0a at `b3f465d`. I recorded that the July 14, 2006 condition was only in the note, but didn't treat it as a gap. The summary listed who can't use BasicMed and left out the condition that stops most new students.

## The commit

- `8bc611e` is the only commit since `b3f465d`. It changes two files: `pathways/P10.json` and `pathways/notes/P10.md`.
- I applied F-1 from reviewer B's "Final" section (`0924429`) to a copy of `b3f465d` and compared the two. The six summaries and the new highlight match word for word. Apart from those, only the version number and the authoring log line differ.
- P18, P24 and P26 are byte-identical to `b3f465d`.
- Compiler: 0 errors for all 35 pathways. All 183 highlights in P10, P18, P24 and P26 are exact.

## R0a, read as a new student who has never had a medical

The summary now says "No BasicMed without an FAA medical held after July 14, 2006". This student has held none, so the answer is no, and they need at least a third-class medical to fly solo. The new highlight quotes 61.23(c)(3)(i)(B) exactly.

"Held after" also fits the rule for a medical issued before that date and still valid after it. The bars that follow still match (c)(3)(ii)(C), (iii) and (iv).

The license, course and exam, (c)(3)(i)(A), (C) and (D), are still only in the note. That matters to someone who has held a medical, not to a new student. "Using BasicMed" points to a program with its own steps, and the summary doesn't say that anyone qualifies. See F-9.

## The shortened summaries

| Card | Rule | Result |
|---|---|---|
| R0b | 61.87(b), (c)(1), (c)(2) | All three conditions kept. "Pass" is gone, but the highlight says "demonstrate satisfactory aeronautical knowledge": F-10 |
| R0d | 61.93(c)(1)-(3) | Same meaning |
| M1 | 61.103(a) | Same meaning. The card's label still says "Private pilot, airplane single-engine" |
| R1c | 61.109(a), (a)(1)-(3) | Hours correct. "Including" is gone: see below |
| B5 | App. B 4(a)(1), 4(b)(1)(i)-(iii) | Hours correct. Same point |

**"3 hours each" without "including": acceptable for this release.** A reader could take the 9 hours as extra to the 40 or 35. That reading is stricter than the rule, so nobody would think they had finished early. The old "Including" wasn't clear either: in the joined summary it came after the knowledge test sentence (Part 61) or the graduation sentence (Part 141). It is a P3: F-10.

## The whole chart

I read all 23 cards against their rules and the joined summary in each case below. None reads as looser than the rule.

| View | From "Nothing" | From "Student pilot" |
|---|---|---|
| Part 61 | 200 words, 15 cards | 186 words, 14 cards |
| Part 141 | 199 words, 16 cards | 185 words, 15 cards |

Starting from "Student pilot" removes only the student certificate step. The medical, solo and cross-country cards all stay.

This chart still has no TSA card or note, as on main. That is outside a text correction, and `wip/zero-to-hero` adds them.

## P26 with P10 v9

- The joined summary now says "Then the private certificate (age 17)." It is 114 words in both views, down from 115. The meaning is the same.
- R0a shows from "Nothing" and "Student pilot", with the new highlight.
- Nothing else changed in any of the 12 walks.

## For a later version

**F-9 (P3). R0a's highlights don't include the BasicMed course and exam.**
- Add 61.23(c)(3)(i)(C): `Complete the medical education course` and `during the 24 calendar months before`
- Add 61.23(c)(3)(i)(D): `Receive a comprehensive medical examination from a State-licensed physician during the 48 calendar months before`

**F-10 (P3). Two short summaries could be clearer.** The R0c and R1f edits make room.
- R1c and B5: `Training includes 3 hours each of cross-country, night and instrument.`
- R0b: `Before solo: passed instructor's knowledge test, logged pre-solo training, proficiency judged by an authorized instructor.`
- R0c: `Solo needs a make-and-model endorsement from an instructor who gave the training within 90 days before the flight. The endorsement stays current only if an authorized instructor updates the logbook every 90 days.`
- R1f: `3 hours dual test prep within 2 calendar months.`

F-9 and F-10 were compiled together on a copy of `8bc611e`: 0 errors, no summary over 200 words. F-7 still applies to R0a's note.

**Not verified:** no build or simulator was run, and no flight instructor has reviewed the text. The walks use a Python port of the app's layout code.
