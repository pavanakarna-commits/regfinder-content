# Zero to hero re-check B: P10, P04, P01 and P09

- **QA:** studio QA (qa-engineer agent). I didn't write or edit any of this content.
- **Date:** 2026-12-28. **Content:** `wip/zero-to-hero` @ `6b3bd2f`, compared with `f34733c` and `main` @ `8d86354`. **Pack:** 21, opened read-only.
- **Scope:** the `f34733c..6b3bd2f` diff, and every card, summary and note in the four pathways as they stand. P24, P26 and P18 belong to review A.
- **Method:** I read the cited sections with their sibling paragraphs and headings. In the long lists by aircraft category, I read the airplane single-engine parts. All 300 highlights are exact, unique and in active sections (my own checker), and `pipeline/pathways.py check` gives 0 errors. I traced both P10 starting points in both training views with a Python port of the app's trimming logic, not the app itself.
- `check` blocks and pathways are untouched. No build or simulator was run.

## Sign-off

| Pathway at `6b3bd2f` | Decision | Reason |
|---|---|---|
| P10 v7 | **PASS** | No P0 or P1. Two P2: C-4, C-5 |
| P04 v6 | **PASS** | No P0 or P1. One P2: C-6 |
| P01 v8 | **FAIL** | C-1, C-2 |
| P09 v3 | **FAIL** | C-3 |

The scale is the one from review B: P1 blocks sign-off, P2 should go in the same edit, P3 is optional. A PASS covers that exact commit; any later text change, including the P2 fixes here, needs its diff checked.

**All three P1s are already on `main`.** This edit didn't cause them; they surfaced because P01 and P09 were read in full. The one regression from this edit is C-7.

## Findings

No P0. The appendix has exact replacement text for every P1 and P2, and for the P3s marked "App.".

### P1

**C-1. P01 `E5a` (within 25 nm) leaves out most of the conditions.** The card says "training there and its own endorsement". 61.93(b)(1)(i) also requires that the training "includes flight in both directions over the route". The endorsement must come from the instructor who gave the training (ii), the student needs a solo endorsement (iii), and the instructor must have found the student proficient for the flight (iv). None of this is in the summary or a highlight, so an instructor could sign after training at the other airport only. P10 `N3` has all five conditions.

**C-2. P01 `E6b` (Class B airport) mentions no training.** 61.95(b)(1) requires ground and flight training "received at the specific airport for which the solo flight is authorized". The card says only "its own endorsement within 90 days". `E9` doesn't fill the gap: its highlight stops at "in that Class B airspace", before "or at that airport". P10 `N5` is right.

**C-3. P09 `S11` label says "one endorsement"; the rule needs more.** 61.93(b)(2) requires a proficiency endorsement (ii), a solo endorsement (iii) and the cross-country endorsement under paragraph (c) (iv). Only the separate endorsement for each flight is waived. The summary leaves out the paragraph (c) endorsement, and the highlight shows only the waiver. P10 `N4` and P01 `E5b` are right.

### P2

**C-4. P10 `K0`: add the waiting period.** `K0` highlights the notice to TSA (1552.51(a)) but not the wait that follows it (1552.51(e), or (f) for expedited processing). The notice and wait apply to each training event, so they return with a new event, not only at the start. From "Student pilot", `K0` is the only TSA card, so the wait never appears.

**C-5. P10 `N5` (Class B airports) appears one step too late.** It sits in Solo cross-country, but 61.95(b) covers solo flight "to, from, or at" such an airport. A student based at one needs it for the first solo, and at the airports listed in Appendix D, section 4, can't solo at all (91.131(b)(2)). **Fix:** move the card to First solo, after `N2`: edges `M0→N5→FS` replace `FS→N5→XC`. The text stays the same.

**C-6. P04 `L6` covers only half of 61.195(h).** The label and highlights cover flight training for initial instructor applicants, (h)(2). Paragraph (h)(1) limits **ground** training too: 24 calendar months and 40 hours given, or 100 hours given in an FAA-approved course. This matters more now that `R4` tells applicants to log ground training.

**C-7. P09 `S7` lost "night" before "navigation" (regression).** On `main` it read "night navigation near it". 61.87(o)(2) requires "Navigation training **at night**". P01 `E3` has the same ambiguity: "night training at, and navigation near". `S7` also never says the endorsement is for the specific make and model (61.87(o)(3)).

**C-8. P09 has no 90-day logbook update.** `S6` gives 61.87(n) but not (p)(4), "provided an authorized instructor updates the student's logbook every 90 days thereafter". P01 `E2` and P10 `L1` both have it. A student who trained recently but has no update would read `S6` as enough.

**C-9. Class B area cards say "training"; the rule says "both ground and flight training".** P01 `E6`, P09 `S12` and `S13`. The highlights on the first two show flight training only.

**C-10. P01 leaves out conditions on who may sign.** P01 is for the instructor who signs, so these matter there:
- `E4`: the category endorsement comes from "the authorized instructor who conducted the training" (61.93(c)(1)).
- `E7`: the instructor conducted the training or reviewed the home study (61.103(d)(1)).
- `E8`: the instructor conducted the training (61.103(f)(1)).
- `E9`, "what the CFI must have done": missing the findings that the student is prepared (61.195(d)(1)(ii)) and proficient (d)(3)(ii), and, for cross-country, the weather review and current solo endorsement (61.93(d)(2), (d)(5)).

### P3

- **C-11. P01 `E2`:** in "It stays current", "It" could mean the training or the flight. Say "The endorsement". App.
- **C-12. P09 `S14`:** highlight "meets the requirements of § 61.23(c)(3)", the paragraph with the BasicMed disqualifiers. App.
- **C-13. P09 `S8`:** the summary's training condition has no highlight. Add 61.93(a)(3). App.
- **C-14. P01 `E8`:** the label's "last 2 months" are calendar months before the month of application. The highlight says so.
- **C-15. P04 `M0`:** "Be 18" should be "Be at least 18".
- **C-16. P01 `E5a`, P09 `S10`:** "practise" is British spelling. The rule uses "practice". App.

## Rulings on the focus items

| Item | Ruling |
|---|---|
| 61.87(n) and (o)(3) | **I agree with review A: the 90 days date the training.** "Within the 90 days" follows "who gave the training". Where the FAA means the endorsement, it says so: 61.95(a)(2) and (b)(2), "the endorsement is **dated** within". AC 61-65K A.5 counts the night endorsement "from the date the flight training at night was received". AC ¶20.1 says some endorsements last 90 days "from the date of endorsement", which fits the separate update in (p)(4) |
| Same wording in all three | P10 `FS`, `R0c`, `N1`; P01 `E2`, `E3`; P09 `S6`, `S7` all date the training, in the rule's order. Open: C-7 and C-8 |
| Does the update need new training? | The rule doesn't say. AC sample A.7 has the instructor certify "the required training". No card takes a side, which is right |
| P10 three TSA cases (`G0a`, `G0b`, `G0c`) | Correct against 1552.3, 1552.7(a)(1) to (3) and 1552.15(c). `G0b` has both waits, the condition for the short one, and the bar after expiry |
| P10 `K0` | Right to add, and right not to be optional. Needs C-4 |
| P10 medical and BasicMed in First solo | Correct. 61.83 has no medical requirement; 61.23(a)(3)(i) applies when using the privileges. `R0h` has all three disqualifiers, and its label no longer suggests that a license is enough |
| P10-12, `T1` not reordered | Accept. It is a provider duty shown before training. Nothing in it reads as a student condition |
| P10-17, `R1b` note | Accept. It matches AC 61-65K ¶10.2: "evidence", and "appropriate to the certificate or rating sought". The card still asks for the endorsement first |
| P04-1, `O2` type ratings | Accept. The label is broader than the rule, on the strict side; the highlight and `L3` say "not limited to VFR" |
| P04-3, "required knowledge tests" | Accept. The fundamentals test has exemptions (61.183(e)), so "required" is accurate |
| P09-1, `S7` | Dating the training is right. The new wording isn't: C-7 |
| Four shortened P09 summaries | `S2`, `S4`, `S6` and `S9` lost only articles. No qualifier was dropped. The loss is in `S7`, which was rewritten |
| P04 `R4`, 61.185 | Correct. (a)(1) keeps its exemption. Leaving out (a)(3) is right: it applies where "instrument flight instructor privileges are sought". No home-study option exists |
| P04 `L10`, 61.193 | Correct. "Within the limitations" and the bar in (c) are both highlighted. "Certain checking events" is left out, on the strict side |

## Card by card

"OK" means the label, summary, highlights and note match the full section.

**P10 v7**

| Cards | Result |
|---|---|
| T0, T1, G0, G0a, G0b, G0c | OK |
| M0, R0f, R0g | OK |
| FS, R0a and note, R0h, R0b, R0p, R0c, N1, N2, L1, L2 | OK |
| K0 | C-4 |
| XC, R0t, R0d, R0e, N3, N4 | OK. The exceptions in 61.93(b) are on N3 and N4 |
| N5 | Text OK; position C-5 |
| M1, R1h, R1a, R1c, R1d and note, R1e, R1i, R1f | OK. Alaska note matches 61.110(b) |
| B1 to B8 and note B4 | OK. Appendix B Sections 3(a)(1), 4(b)(1) and 5(a) are the airplane single-engine paragraphs |
| R1b and note, R1k, R1g, N6 | OK |

**P04 v6**

| Cards | Result |
|---|---|
| M0 and TSA note | OK; C-15 |
| R1, R2b and note, R2 and note, R3, R4, R5, R5s, R6, R7, N6, N1 | OK |
| L1, L2, L3, L9x, L4, L5, L7, L8, L10 | OK |
| L6 | (h)(2) OK; (h)(1) missing, C-6 |
| O1, O2 | OK |
| F1, F2 | OK. Appendix F Sections 3(a)(1) (initial issue) and 4(a)(1) (airplane) are the right paragraphs |

**P01 v8**

| Card | Result |
|---|---|
| E1, E5b, E10, note E2 | OK |
| E2 | OK; C-11 |
| E3 | C-7 |
| E4 | C-10 |
| E5a | **C-1** |
| E6 | C-9 |
| E6b | **C-2** |
| E7, E8, E9 | C-10; E8 also C-14 |

**P09 v3**

| Card | Result |
|---|---|
| S0 and note, S1, S2, S3, S4, S5, S9 and note, S10 | OK |
| S14 and note | OK; C-12 |
| S6 | C-8 |
| S7 | C-7 |
| S8 | OK; C-13 |
| S11 | **C-3** |
| S12, S13 | C-9 |

## Correction to review B

B-1 in `qa/z2h-review-B.md` cited the wrong paragraph. Part 141 Appendix I Section 4(b)(2) (55 hours) covers an additional category **and** class. The class-only course is Section **4(k)(2)**: 10 hours. The finding stands: "no minimum training time" is wrong for a Part 141 course. I corrected the citation and card `A2` there. At `6b3bd2f`, P26 `A2` already cites 4(k)(2).

## Not checked

- The app itself: no build or simulator, so nothing here shows how the cards look on a phone.
- Whether the P2 fixes read well in the app. The compiler checks length and exact quotes, not meaning.

## Appendix: replacement text

I applied everything below, plus the C-5 move, to a scratch copy: **0 compiler errors in all 35 pathways, no label over 60 characters.** Summary words (cap 200): P01 197, P09 198, P10 200 and 199, P04 166 and 189, P26 200 in both views. P09 has little room, so `S0` and `S8` are shortened to make space. Highlights listed here are added, or replace the ones on the same paragraph; all others stay.

**P01 `E2`**

- Summary: "Solo needs a make-and-model endorsement from an instructor who gave the training within the 90 days before the flight. The endorsement stays current only if an authorized instructor updates the logbook every 90 days."

**P01 `E3`**

- Summary: "Night solo: night training at the solo airport, night navigation training near it, and a make-and-model endorsement from an instructor who gave that training within the 90 days before the flight."

**P01 `E4`**

- 61.93(c)(1): "solo cross-country endorsement from the authorized instructor who conducted the training" + "for the specific category"

**P01 `E5a`**

- Summary: "Solo to an airport within 25 nm: training there and both ways over the route, a solo endorsement and that instructor's own endorsement; only to practice takeoffs and landings."
- 61.93(b)(1)(i): "flight training at the other airport, and that training includes flight in both directions over the route"
- 61.93(b)(1)(ii): "The authorized instructor who gave the training endorses the student pilot's logbook authorizing the flight"
- 61.93(b)(1)(iii): "has a solo flight endorsement in accordance with § 61.87"
- 61.93(b)(1)(iv): "has determined that the student pilot is proficient to make the flight"

**P01 `E6`**

- Summary: "Class B solo: ground and flight training on that airspace, flown in it, and an endorsement dated within 90 days."
- 61.95(a)(1): "both ground and flight training" + "the flight training was received in the specific Class B airspace area"

**P01 `E6b`**

- Summary: "Class B airport solo: ground and flight training at that airport and its own endorsement dated within 90 days; listed airports bar student solo."
- 61.95(b)(1): "both ground and flight training from an instructor authorized" + "received at the specific airport for which the solo flight is authorized"

**P01 `E7`**

- 61.103(d)(1): "Conducted the training or reviewed the person's home study"

**P01 `E8`**

- 61.103(f)(1): "Conducted the training in the areas of operation"

**P01 `E9`**

- 61.195(d)(1)(ii): "Determined that the student is prepared to conduct the flight safely"
- 61.195(d)(3)(i): "ground and flight training in that Class B airspace or at that airport"
- 61.195(d)(3)(ii): "Determined that the student is proficient to operate the aircraft safely."
- 61.93(d)(2): "Reviewed the current and forecast weather conditions and has determined that the flight can be completed under VFR"
- 61.93(d)(5): "Determined that the student's solo flight endorsement is current"

**P09 `S0`**

- Summary: "Not as PIC with a passenger, for compensation or hire (or carrying property for it), or in furtherance of a business."

**P09 `S14`**

- 61.89(d): "may act as pilot in command of an aircraft without holding a medical certificate" + "holds a valid U.S. driver's license, meets the requirements of § 61.23(c)(3)" + "the conditions of § 61.113(i)"

**P09 `S6`**

- Summary: "From an instructor who gave the training within 90 days before the flight; logbook updated every 90 days."
- 61.87(p)(4): "provided an authorized instructor updates the student's logbook every 90 days thereafter"

**P09 `S7`**

- Summary: "Night pattern work at, and night navigation near, that airport; make-and-model endorsement from an instructor who gave that training within 90 days before the flight."
- 61.87(o)(3): "specific make and model" + "by an authorized instructor who gave the training within the 90-day period preceding the date of the flight"

**P09 `S8`**

- Summary: "Needs cross-country training and endorsements."
- 61.93(a)(3): "must have received ground and flight training from an authorized instructor on the cross-country maneuvers and procedures"

**P09 `S10`**

- Summary: "With route and airport training and an endorsement; only to practice takeoffs and landings."

**P09 `S11`**

- Label: "Repeated solo XC within 50 nm: not endorsed flight by flight"
- Summary: "Route training both ways, proficiency and cross-country endorsements; none per flight."
- 61.93(b)(2)(i): "flight training in both directions over the route"
- 61.93(b)(2)(ii): "certifying that the student is proficient to make such flights"
- 61.93(b)(2)(iii): "has a solo flight endorsement in accordance with § 61.87"
- 61.93(b)(2)(iv): "has a solo cross country flight endorsement in accordance with paragraph (c) of this section" + "separate endorsements are not required to be made for each flight"

**P09 `S12`**

- Summary: "Ground and flight training on that area; endorsement dated within 90 days."
- 61.95(a)(1): "both ground and flight training" + "the flight training was received in the specific Class B airspace area"

**P09 `S13`**

- Summary: "Ground and flight training there, 90-day endorsement; at listed airports only private pilots or higher may take off or land."
- 61.95(b)(1): "both ground and flight training from an instructor authorized" + "received at the specific airport for which the solo flight is authorized"

**P10 `K0`**

- Label: "Not citizen, national, DoD endorsee: TSA valid, notice, wait"
- 49 CFR 1552.51(e): "if more than 30 days have elapsed since TSA acknowledged receipt"
- 49 CFR 1552.51(f)(1): "More than 5 business days have elapsed since TSA acknowledged receipt"
- 49 CFR 1552.51(f)(2): "the candidate is eligible for expedited processing"

**P04 `L6`**

- Label: "Limit: training initial CFI applicants, ground and flight"
- 61.195(h)(1)(i): "has held that certificate for at least 24 calendar months, and has given at least 40 hours of ground training"
- 61.195(h)(1)(ii): "has given at least 100 hours of ground training in an FAA-approved course"
