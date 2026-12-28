# Zero to hero final check B: P10, P04, P01 and P09

- **QA:** studio QA (qa-engineer agent). I didn't edit any pathway. Some of the text under review is replacement text I proposed in the re-check; two of the findings below are faults in it.
- **Date:** 2026-12-28. **Pack:** 21, opened read-only.
- **Content:** `wip/live-corrections` @ `8136c4e` against `main` @ `8d86354`; `wip/zero-to-hero` @ `d8c73b3` against `6b3bd2f`. P24, P26 and P18 belong to review A.
- **Method:** I checked every changed card, summary and note against its whole section, then read the unchanged cards of the live versions too. All highlights are exact, unique and in active sections (224 live, 336 zero-to-hero). The compiler gives 0 errors on both branches. I also read each pathway's summary as one paragraph, the way the app shows it.
- No pathway or `check` block was edited, and no build or simulator was run.

## Sign-off

**Superseded by the "Final" section at the end, which covers `b3f465d` and `4aebb2c`.**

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

## Final

- **Content:** `wip/live-corrections` @ `b3f465d` (from `8136c4e`) and `wip/zero-to-hero` @ `4aebb2c` (from `d8c73b3`). This section replaces the sign-off table at the top.
- **Standard:** FAIL only for a P0 or P1. Each PASS is also a chart I would publish as it stands, and covers that exact commit.

| Pathway | `wip/live-corrections` @ `b3f465d` | `wip/zero-to-hero` @ `4aebb2c` |
|---|---|---|
| P01 v10 | **PASS** | **PASS** (same file) |
| P04 | v6 **PASS** | v8 **PASS** |
| P09 v5 | **PASS** | **PASS** (same file) |
| P10 | v8 **FAIL**: F-1 (P1) | v10 **PASS** |

P01 and P09 are byte-identical in the two branches, as are their notes files. Both branches compile with 0 errors, and all highlights in these four are exact (240 live, 348 zero-to-hero).

### F-1 (P1, live P10 only): a new student can conclude that BasicMed is open to them

The live summary now says: "unless using BasicMed. No BasicMed if the last medical was suspended or revoked, or the last special issuance withdrawn or application denied." That reads as the full list of who is barred. The bar that stops most new students is missing: they must have held an FAA medical certificate at some point after July 14, 2006 (61.23(c)(3)(i)(B)). A student who has never had a medical has nothing suspended, withdrawn or denied, so they would conclude that they qualify.

The condition isn't in the summary or in any highlight. It is only in the card's note, which appears after tapping the card. In the app's source, the summary card, VoiceOver summary, chart and exports show at most "Ask an examiner or FSDO" in its place. `8136c4e` and `main` say only "unless using BasicMed", with no list of who is barred, so this is new in `b3f465d`.

**Exact fix, live P10.** All of it goes in together, because the shorter sentences make room.

- `R0a` summary: "Solo and private flying need at least third class, unless using BasicMed. No BasicMed without an FAA medical held after July 14, 2006, or if the last was suspended or revoked, or the last special issuance withdrawn or application denied."
- `R0a` add highlight, 61.23(c)(3)(i)(B), before (c)(3)(ii): "At any point after July 14, 2006, have held a medical certificate"
- `R0b` summary: "Before solo: instructor's knowledge test, logged pre-solo training, proficiency judged by an authorized instructor."
- `R0d` summary: "Each solo cross-country needs endorsements, including one after planning review."
- `M1` summary: "Then the private certificate (age 17)."
- `R1c` and `B5` summary: "3 hours each of cross-country, night and instrument."

Tested on a scratch copy: 0 errors, summary 200 words (Part 61) and 199 (Part 141). Applied word for word, P10 needs only a diff check to pass.

### P04 `R2`, both branches: does the P07 glider and balloon fault apply? No

- P04 covers one certificate: flight instructor, airplane single-engine. The title and the milestone card both say so. 61.23(b)(6)(ii) is for a flight instructor certificate with a glider rating, (b)(6)(i) for a sport pilot rating in a glider or balloon, and (b)(5) for a commercial pilot with a balloon rating. This chart leads to none of them.
- So "needed only when acting as PIC or required crew" is right for every pilot this chart covers. P07 is different: it covers reviews in gliders.
- I agree with Y-1 for P07 but wouldn't copy its text here. It would add exceptions, and two highlights, for certificates this chart doesn't cover.
- The card itself doesn't say "airplanes". Optional text is under F-3.

**Safety pilot text: correct.** 91.109(c)(1) requires a safety pilot in the other control seat for simulated instrument flight, so an instructor in that seat is required crew. 61.23(a)(3)(ii) then requires at least a third-class medical, "except when operating under" BasicMed, and (c)(1)(vii) allows BasicMed as PIC or required crew. The rule doesn't use the words "required crew" for a safety pilot, so it is right that the note is marked as an interpretation.

### BasicMed text against 61.23(c)(3) and 68.9

| Point | Live `R0a` | Zero-to-hero `R0h` |
|---|---|---|
| "Last" or "most recent" on each bar | Correct on all three | Correct on all three |
| Medical held after July 14, 2006 | Note only: **F-1** | Highlighted; also in the `R0a` note |
| Special issuance conditions, 68.9(a) | Correct. "Some" is right, because each list is limited | Correct |
| Heart conditions | "One-time special issuance for each diagnosis" is highlighted | Same |
| Physician's care, (c)(3)(i)(E) | Correct | Correct |
| Course and exam | In the note, without the 24 and 48 months | Highlighted with both periods |
| Specialist's judgment, 68.9(c)(1) and (d)(1) | Missing: F-2 | Missing: F-2 |
| Can a new student conclude they qualify? | **Yes: F-1** | No. The label says "all its conditions, not just a license", and the summary has no partial list |

### Diff check

- P01 `E5b`, `E6`; P09 summaries, `S11`, `S13`; live P10 `R0b`, `R0d`; zero-to-hero P10 `N4`: word for word as I proposed.
- **P09 summary, read as a pilot would, in the app's order (requirements, then limits):** D-1 is fixed. Each sentence now carries its own condition, and "none per flight" is tied to repeated flights to one airport within 50 nm. One small gap is F-4.

### For a later version

Tested together with F-1 on both branches: 0 errors, no summary over 200 words.

- **F-2 (P2), live P10 `R0a` note and zero-to-hero P10 `R0h` note.** 68.9(c)(1) and (d)(1) also rule BasicMed out on a specialist's judgment, or when a driver's license is revoked because of the condition. Add before "See the medical pathway.": "With a diagnosed mental health or neurological condition, BasicMed also doesn't apply if your State-licensed medical specialist judges that it makes you unable to fly safely or may reasonably be expected to, or if your driver's license is revoked because of it."
- **F-2, zero-to-hero P10 `R0h` note,** so that its list is complete too. Replace "BasicMed is ruled out if the last medical" with "BasicMed is ruled out if you have held no FAA medical certificate after July 14, 2006, if the last medical".
- **F-3 (P3), P04 `R2` summary, both branches:** "Later, instructing in airplanes needs a medical or BasicMed only as PIC or required crew, including safety pilot in simulated instrument flight."
- **F-4 (P3), P09, both branches.** The joined summary doesn't say that the night sentence is about night solo.
  - `S7` summary: "Night solo: night pattern work at, and night navigation near, that airport; make-and-model endorsement from an instructor who gave that training within 90 days before the flight."
  - `S1` summary: "Not below 3 statute miles visibility by day, 5 at night, or without visual reference to the surface."
  - `S4` summary: "Before solo: instructor's knowledge test (rules, local airspace, aircraft), wrong answers reviewed."

**Not checked:** the app on screen. Where the note appears comes from reading the app's source.
