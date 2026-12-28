# Zero to hero final check B: P10, P04, P01 and P09

- **QA:** studio QA (qa-engineer agent). I didn't edit any pathway. Some of the text under review is replacement text I proposed in the re-check; two of the findings below are faults in it.
- **Date:** 2026-12-28. **Pack:** 21, opened read-only.
- **Content:** `wip/live-corrections` @ `8136c4e` against `main` @ `8d86354`; `wip/zero-to-hero` @ `d8c73b3` against `6b3bd2f`. P24, P26 and P18 belong to review A.
- **Method:** I checked every changed card, summary and note against its whole section, then read the unchanged cards of the live versions too. All highlights are exact, unique and in active sections (224 live, 336 zero-to-hero). The compiler gives 0 errors on both branches. I also read each pathway's summary as one paragraph, the way the app shows it.
- No pathway or `check` block was edited, and no build or simulator was run.

## Sign-off

| Pathway | `wip/live-corrections` @ `8136c4e` | `wip/zero-to-hero` @ `d8c73b3` |
|---|---|---|
| P01 v9 | **PASS** | **PASS** (same file) |
| P09 v4 | **PASS**, but apply D-1 before publishing | **PASS** (same file), same advice |
| P10 | v6 **PASS** | v8 **PASS** |
| P04 | v5 **PASS** | v7 **PASS** |

**No P0 or P1.** The three P1s from the re-check (C-1, C-2, C-3) are fixed. P01 and P09 are byte-identical in the two branches, as are their notes files.

Each PASS covers the exact commit named. If the replacement text below is applied word for word, only a diff check is needed. Apply the P01 and P09 fixes to both branches so the files stay identical.

## Findings

### P2

**D-1. P09: the summary loses the conditions that are only in the card labels.** The app joins the summary sentences into one paragraph without labels, on screen, in VoiceOver and in the export. The paragraph now reads:

> "...plus one per flight after planning review. With route and airport training and an endorsement; only to practice takeoffs and landings. Route training both ways, proficiency and cross-country endorsements; **none per flight**. Ground and flight training on **that area**; ..."

- "None per flight" is missing its condition: repeated flights to an airport within 50 nm (61.93(b)(2)). It also contradicts the sentence two before it.
- "Only to practice" is missing "within 25 nm" (61.93(b)(1)).
- "That area" and "there" never say Class B. `main` still said "that specific Class B area", so this part is a regression, and it came from my replacement text.

`main` has the first two gaps as well. I rate this P2, not P1, because the `S10`, `S11`, `S12` and `S13` labels and highlights in the chart below state the conditions correctly. It is a close call, and the reason I'd fix it before publishing. **Fix:** self-contained sentences, below.

**D-2. P01 `E5b`, P09 `S11`, P10 `N4` (zero-to-hero): training at the airport isn't shown.** 61.93(b)(2)(i) requires training both ways over the route "including entering and exiting the traffic patterns, takeoffs, and landings at the airports to be used". The cards show only the route. I missed this in the re-check, where I called `E5b` and `N4` right. **Fix:** one more highlight on each.

**D-3. P10 v6 `R0b` (live only, unchanged card): no proficiency finding.** 61.87(c)(2) requires proficiency "as judged by an authorized instructor" before solo. The live card has only the test and the logged training. Zero-to-hero already has it in `R0p`.

### P3

- **D-4. P01 `E6`:** "on that airspace, flown in it" is awkward (my wording). Replacement below.
- **D-5. P09 `S13`:** the highlight starts at "unless", so it doesn't show what is barred. Replacement below.
- **D-6. P10 v6 `R0d` (live only, unchanged):** the make-and-model endorsement, 61.93(c)(2), isn't highlighted. Replacement below.

## Rulings on what the author changed

| Item | Ruling |
|---|---|
| C-8, P09 `S6`: "then updated by an authorized instructor" | Better than my text. It says who, and "then" keeps the rule's "thereafter" |
| P01 `E2`, P10 v6 `R0c`: "every 90 days thereafter" | Correct, and the rule's own word |
| C-9, P09 `S13`: "listed airports bar student solo" | Correct. 91.131(b)(2) bars takeoff and landing unless the pilot in command holds at least a private certificate, and a solo student doesn't. Dropping "private pilots or higher" loses nothing for a student. See D-5 |
| C-13, P09 `S8`: "Beyond 25 nm or landing elsewhere" | Correct against 61.93(a)(1) and (a)(3). It keeps the subject that my version dropped |
| P09 `S10` highlights | All five conditions of 61.93(b)(1) are now shown |
| P01 `E5b` | The added solo endorsement, (b)(2)(iii), is right. See D-2 |
| P01 `E6`, `E6b` | The added highlights are right: the endorser "gave the student pilot flight training", and the proficiency finding in (a)(3) and (b)(3) |
| P10 `K0`: "TSA valid, wait over" | Correct, and clearer than my label. The 30-day wait, the 5-business-day wait and the condition for the short one are all highlighted. The notice to TSA is still highlighted |
| P10 `N5` in First solo | Correct. It shows in step 3 from both starting points, in both training views |
| P04 `L6` | Correct. The added lead-in from (h)(1) shows who the limit protects |
| P04 v7 TSA note, `F1` order | Correct. TSA makes the eligibility decision (1552.31(c)) |
| P10 v6 `R1g`, `R0a`, `R1b` note | Correct against 61.39(a)(6), 61.23(a)(3) and AC 61-65K ¶10.2 |
| P04 v5 `R1`, `R3`, `R4`, `R5`, `R7`, `L4`, `O1` | Correct. Same text as already passed in P04 v6 |

The live P10 and P04 still have no TSA, night solo, Class B or retest cards. Those need new cards, so they arrive with zero-to-hero. They are gaps, not wrong statements.

## Not checked

- The app on a device or simulator. I read the summary behavior in the app's source.
- P26 as a whole, which embeds P10 and P04 (review A).

## Replacement text

Applied together to scratch copies of both branches: **0 compiler errors, all highlights exact, P09 summary 200 words, P01 199.** P01 and P09 stay identical across the branches.

**P09** (both branches). To make room, `S8` and `S14` lose their summaries. `S9` takes over the `S8` content. The `S14` label, highlights and note still carry the BasicMed conditions.

- `S4` summary: "Before solo: instructor's knowledge test (rules, local airspace, aircraft), with wrong answers reviewed."
- `S6` summary: "Solo endorsement: from an instructor who gave the training within 90 days before the flight; logbook then updated by an authorized instructor every 90 days."
- `S7` summary: "Night pattern work at, and night navigation near, the solo airport; make-and-model endorsement from an instructor who gave that training within 90 days before the flight."
- `S8`, `S14`: remove the summary.
- `S9` summary: "Beyond 25 nm or landing elsewhere: cross-country training, category and make-and-model endorsements, plus one per flight after planning review."
- `S10` summary: "Within 25 nm, only to practice takeoffs and landings: route and airport training and an endorsement."
- `S11` summary: "Repeated flights to one airport within 50 nm: route and airport training, proficiency and cross-country endorsements; none per flight."
- `S11` 61.93(b)(2)(i): "flight training in both directions over the route" + "takeoffs, and landings at the airports to be used"
- `S12` summary: "Class B area: ground and flight training on it; endorsement dated within 90 days."
- `S13` summary: "Class B airports: ground and flight training there, 90-day endorsement; listed airports bar student solo."
- `S13` 91.131(b)(2): "those airports listed in section 4 of appendix D to this part unless the pilot in command holds at least a private pilot certificate"

**P01** (both branches)

- `E5b` 61.93(b)(2)(i): "flight training in both directions over the route" + "takeoffs, and landings at the airports to be used"
- `E6` summary: "Class B solo: ground and flight training on that airspace (the flights in it) and an endorsement dated within 90 days."

**P10 v6** (live)

- `R0b` summary: "Before solo: pass the instructor's knowledge test, log the pre-solo training and show proficiency to an authorized instructor."
- `R0b` add 61.87(c)(2): "Demonstrated satisfactory proficiency and safety, as judged by an authorized instructor"
- `R0d` add 61.93(c)(2): "for the specific make and model of aircraft"

**P10 v8** (zero-to-hero)

- `N4` 61.93(b)(2)(i): "flight training in both directions over the route" + "takeoffs, and landings at the airports to be used"
