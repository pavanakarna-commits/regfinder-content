# Zero to hero stage 2, legal text review B: P18, P24, P26

- **QA:** studio QA (qa-engineer agent). No pathway or `check` block was edited; no build or simulator was run.
- **Date:** 2026-12-28. **Content:** `wip/zero-to-hero` @ `ed6b8ac`, against `main` @ `743087b`.
- **Pack:** live pack 22, opened read-only. Its SHA-256 (`794d842f...`) matches the pack's manifest.
- **Endorsements:** checked against AC 61-65K, Appendix A.
- `4c954cc`, now the head of the branch, doesn't change P18, P24, P26, P10 or P04, so these results also hold there.

## Sign-off

| Pathway | Result | P0 | P1 | P2 | P3 |
|---|---|---|---|---|---|
| P18 v10 | **PASS** | 0 | 0 | 0 | 2 |
| P24 v10 | **PASS** | 0 | 0 | 0 | 1 |
| P26 v11, as compiled, Part 61 and Part 141 | **PASS** | 0 | 0 | 1 | 3 |

The P2 (E-1) is on a card P26 borrows from P04. Nothing here blocks publishing.

**The replacement text below is mine, so another reviewer has to approve it.** If any of it is applied, that needs its own check.

## Findings

### P2

**E-1. P04 `O1` and `O2` (P26 `S04/O1`, `S04/O2`): no endorsement tag, although the AC has a sample for each.** An additional instructor rating must meet 61.183 (61.191(a)), which includes the logbook endorsement in 61.183(g). AC 61-65K has A.47 for a category and class rating and A.48 for the instrument rating. Every other checkride card carries its tag, so these two read as if no endorsement were needed. P04 is with reviewer A; I report it because P26 shows the cards.

- **`O1`:** add the cite 61.183(g), "Receive a logbook endorsement from an authorized instructor on the areas of operation", and `"endorsements": ["A.47"]`. This compiles.
- **`O2`:** the same cite, and `"endorsements": ["A.48"]`. A.48 isn't in `endorsements.json` yet, so I couldn't compile this one.
- Both add a line to P26's PDF, which is at its page cap in the Part 141 view. **I haven't measured the PDF.** Check the page count before applying.

### P3

**E-2. P18 `C2`: the summary can say more exactly which hours count.** Appendix C 4(b)(2)-(4) uses the hours *required* by the course or by the section. "The course's flight hours" could be read as the hours flown. The 40 and combined 50 percent highlights also stop before "whichever is less". P26 doesn't show this sentence.

- **Summary:** "Of the flight hours the course or the rule requires, whichever is less: simulator credit at most 50 percent, training devices 40 percent, and 50 percent combined; less for a basic aviation training device."
- **4(b)(3), first highlight:** "cannot exceed 40 percent of the total flight training hour requirements of the course or of this section, whichever is less"
- **4(b)(4) highlight:** "if used in combination, cannot exceed 50 percent of the total flight training hour requirements of the course or of this section, whichever is less"

**E-3. P18 `R6`: training on the areas of operation (61.65(a)(5)) has no highlight.** P24 `R9` shows the equivalent, 61.127(a). For a later version: add 61.65(a)(5), "Receive and log training on the areas of operation". It adds a line to P26's PDF.

**E-4. P24 `R7`: the summary doesn't say what the 2 calendar months are counted from.** The highlight does. **Summary:** "3 hours of dual test prep in a single-engine airplane within the 2 calendar months before the month of the test." (P24 Part 61 goes from 166 to 173 words. P26 doesn't show it.)

**E-5. P26, start "Commercial single-engine": step 8 leaves out two borrowed cards.** The step has a practical test but no retest card (61.49, A.77), and it shows the complex, high performance and pressurized cards but not tailwheel (61.31(i) covers any tailwheel airplane). **Fix:** add the edges `["S24/N6", "A"]` and `["S24/X4", "A"]` next to the existing `S24/X3` edge. In my layout check only this start changes, by two cards in each view; the full route is the same.

**E-6. P10 `N3` (P26 `S10/N3`): `when` leaves out "at another airport".** 61.93(b)(1) is about landing practice at another airport. "Landing practice within 25 NM" also describes the home airport, so a student could think the endorsement is needed there too. **`when`:** "Landing practice elsewhere within 25 NM" (39 characters).

**E-7. Knowledge test cards (P10 `R1b`, P18 `R2`, P24 `R3`): the AC also has A.86, for a reviewed home-study course** (61.35(a)(1)). The current tags are right, and A.86 is an alternative wording, so this is a choice about the list. P18 and P24 would also need a cite to 61.35.

## P18 `C2`, "whichever is less"

Correct. Appendix C 4(b)(2), (3) and (4) each limit credit to a percentage of "the total flight training hour requirements of the course or of this section, whichever is less". The summary applies that to all three limits. "Less for a basic aviation training device" is right, and safer than a bare 25 percent, because 4(b)(3) takes the 25 percent from a different base ("permitted under this paragraph").

## Corrections on main

All of them survive. Every highlight on `main` in P18 (40), P24 (62) and P26 (12) is still there, and so is every note. `C2`'s first highlight only got longer.

| Correction on main | Where it is now |
|---|---|
| P18 `R6`: 61.39(a)(6) and (i)-(iii) | `R6e` |
| P18 `C2`: 25 percent basic device limit, 50 percent combined | `C2` |
| P18 `R2`, P24 `R3`: notes cite AC 61-65K, 10.2, as evidence of ground training | Same cards |
| P24 `R6`, `R8`, `D5`, `D6`: "single-engine airplane" | Same cards |
| P24 `R8n`, `D7`: pattern takeoffs and landings | Same cards |
| P24 `R3`: 61.123(c)(2) | `R3` |
| P24 `R9`: 61.123(e), 61.127(a) | `R9` |
| P24 `R9`: 61.39(a)(6) and (i)-(iii) | `R9e` |
| P26 `A`: "no Part 61 minimum training time"; condition on the knowledge test | `A` |
| P26 `A`: Appendix I 3(c), 15 hours ground; 4(k)(2), 10 hours flight | `A2`, with the course items on `A2b` |
| P26 `A`: 61.39(a)(6) and (i)-(iii) | `A3` |
| P26 `A`: note without the remark about the chart | `A` |
| P26 `S18`, `S04`: summaries name the instrument rating | Same entries |

`A`'s label no longer says "hours: Part 141 only". That is right: the hours are now on cards that only the Part 141 view shows. The Part 141 summary no longer gives the 15 and 10 hours, but `A2`'s label does, in the same step.

## Endorsement tags and `when`

Each tag is on the right card, for a rule the card cites.

| Card | Tag | Rule |
|---|---|---|
| P18 `R2` / P24 `R3` | A.42 / A.38 | 61.65(a)(4) / 61.123(c) |
| P18 `R6e` | A.44 | 61.39(a), the instrument version |
| P24 `R9e`, P26 `A3` | A.1, A.2 | 61.39(a)(6)(i)-(iii) |
| P18 `R6` / P24 `R9` | A.43 / A.39 | 61.65(a)(6) / 61.123(e), 61.127 |
| P18 and P24 `N6` | A.77 | 61.49 |
| P24 `X1`, `X2`, `X3`, `X4` | A.72, A.73, A.74, A.75 | 61.31(e), (f), (g), (i) |
| P26 `A` / `A1` | A.78 / A.76 | 61.63(c) / 61.31(d)(2) |
| P26 `K4` | A.69 | 61.56(a), (c) |

- The tags P26 borrows from P10 and P04 are also on the right cards. The gaps are E-1 and E-7.
- Each `when` on P18, P24 and P26 states the real condition. None makes a mandatory item look optional. `K3` (lapsed instructor) is rightly not optional. The one borrowed `when` to improve is E-6.

## P26 as compiled

| Start | Part 61 | Part 141 |
|---|---|---|
| Nothing | Steps 1-10, 104 cards | Steps 1-10, 106 cards |
| Student pilot | Steps 3-10, 95 | Steps 3-10, 97 |
| Private | Steps 6-10, 66 | Steps 6-10, 67 |
| Private + IR | Steps 7-10, 55 | Steps 7-10, 57 |
| Commercial single-engine | Steps 8-10, 36 | Steps 8-10, 40 |
| Commercial SEL + MEL | Steps 9-10, 30 | Steps 9-10, 32 |

- The TSA card (`S10/K0`) is in the first step of every start after "Nothing", and in step 3 of the full route.
- Part 141 cards appear only in the Part 141 view, and the Part 61 hours only in the Part 61 view.
- Read as one paragraph, the summary is accurate in both views. Both are at the 200-word limit. No condition was cut for length.

## Method

- I read each cited section in pack 22, including Part 141 Appendices C, D and I with their headings, 49 CFR 1552.7, 1552.31 and 1552.51, and AC 61-65K 10.2 and 30.4, which the notes cite.
- The compiler gives 0 errors. All 175 highlights in the three charts are exact, unique and in active sections.
- "Flight or surface visibility" appears in none of the three charts, nor in P10 or P04.
- The steps and card counts come from my copy of the app's layout logic, not from the app itself.
- The E-1 (`O1`), E-2, E-4, E-5 and E-6 changes compile together with 0 errors in a scratch copy, and P26 stays at 200 words.

Left out on purpose and still acceptable, because leaving them out makes the chart stricter, not looser: the Hawaii cross-country exception, simulator credit for commercial training, and simulator options for the complex, high performance and Part 141 multiengine training.
