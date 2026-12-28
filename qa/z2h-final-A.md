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
