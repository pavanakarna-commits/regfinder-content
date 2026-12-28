# QA z2h-A: legal-text review of P10 v6 and P04 v5

- **QA:** qa-engineer agent. I wrote none of this content.
- **Date:** 2026-12-28. **Content:** `f34733c` (`wip/zero-to-hero`), compared with `main` `8d86354`.
- **Pack:** 21, opened read-only. **Guidance:** FAA AC 61-65K (11/14/2025), PDF SHA-256 `34c255d17ffa65c4a2454343c9ab8dfc2a9069e782ecb72a8d53d287e290b2c9`.
- **Severity:** P0 = the text states wrong law. P1 = a missing or contradicted condition could make something look allowed when it isn't. P2 = misleading or incomplete, but the highlight or another card corrects it. P3 = polish.

## Sign-off

| Pathway | Decision | Reason |
|---|---|---|
| **P10 v6** | **FAIL, not signed** | Four P1: TSA waiting period, expired TSA eligibility, BasicMed disqualifiers, and the 90-day limit missing from the first-solo summary |
| **P04 v5** | **FAIL, not signed** | One P1: the new CFII label contradicts 61.195(c) |

No P0. I left the `check` blocks alone. P26 embeds both pathways, so it inherits these findings and can't be signed until they are fixed.

## Mechanics

| Check | Result |
|---|---|
| Spans in P10, P04, P01 and P09 (266), own script | Each occurs exactly once in the cited paragraph |
| Compiler, all 35 pathways, as submitted | 0 errors |
| Pack 21 against the eCFR of 12/22/2026 (latest available), Parts 61, 91, 141 and 49 CFR 1552, every section these four pathways cite | Same text in both directions. The 61.23(d) table was not compared; no card cites it |
| Amendments issued in 2026 | Part 1552: 1552.1 and 1552.3 only ("alien" wording, 02/17/2026), already in the pack. Part 61: none of the cited sections |
| AC 61-65K | The FAA's AC search lists it as the current edition |
| Every replacement below, applied together to a scratch copy | 0 errors for all 35 pathways. Summary words, Part 61 / 141 view: P10 200 / 199, P04 165 / 188, P09 200, P01 166 (cap 200) |
| Step order and start trim | Read from `AnswerLayout` and simulated in a script. The app was not run |

## Findings and replacement text

New spans are exact pack text. "Set" replaces that paragraph's spans; "add" adds a citation.

### P1

**P10-1. G0b drops the waiting period and the bar on training after expiry.**
1552.51(e) lets the provider start only "if more than 30 days have elapsed since TSA acknowledged receipt" of the training event notice. The wait is more than 5 business days if TSA confirms expedited processing (1552.51(f)). 1552.31(d)(2) bars training after eligibility expires. The card reads as eligibility, notice, then train.
- Label: `Not citizen, national or DoD endorsee: TSA first, then wait`
- Add 49 CFR 1552.31 (d)(2): `No candidate may engage in flight training after the expiration`
- Add 1552.51 (e): `if more than 30 days have elapsed since TSA acknowledged receipt`
- Add 1552.51 (f)(1): `More than 5 business days have elapsed since TSA acknowledged receipt`
- Add 1552.51 (f)(2): `the candidate is eligible for expedited processing`

**P10-2. Starting from "Student pilot" hides every TSA condition (ruling f).**
Add this card to the First solo step, before R0b. Don't mark it `optional`: the app would label a legal duty "Optional".
- `K0`, requirement, no summary. Label: `Not a citizen, national or DoD endorsee: TSA still valid`
- 49 CFR 1552.31 (d)(1): `expires 5 years after the date it was issued, unless`
- 1552.31 (d)(2): `No candidate may engage in flight training after the expiration`
- 1552.7 (a)(3): `confirm that TSA has issued a Determination of Eligibility to that candidate and that the determination is valid`
- 1552.51 (a): `must notify TSA through the FTSP Portal of all proposed and actual flight training events`
- Edges: add `["M0","K0"]`, `["K0","FS"]`

**P10-3. R0h leaves out the BasicMed conditions that rule people out (ruling d).**
- Label: `Only with BasicMed: all its conditions, not just a license`
- Add 14 CFR 61.23 (c)(1)(v): `if the flight is conducted under the conditions and limitations set forth in § 61.113(i)`
- Add 61.23 (c)(3)(ii)(C): `Cannot have been suspended or revoked.`
- Add 61.23 (c)(3)(iii): `Authorization for a Special Issuance of a Medical Certificate cannot have been withdrawn`
- Add 61.23 (c)(3)(iv): `cannot have been completed and denied`
- Add 61.89 (d): `holds a valid U.S. driver's license, meets the requirements of § 61.23(c)(3)` and `a student pilot must comply with paragraphs (a) and (b) of this section`

**P10-4. The FS summary lists what first solo needs and drops the 90 days.**
The sentence starts "only after", so it reads as the full list. The version on `main` had the 90 days.
- Summary: `First solo: only after the instructor's knowledge test, logged pre-solo training, proficiency judged by an authorized instructor, and a solo endorsement for the specific make and model from an instructor who gave the training within 90 days before the flight.`

**P04-1. O2's label says a CFII is needed only for instrument-rating training.**
61.195(c) also covers "the instrument training required for commercial pilot and airline transport pilot certificates". L3 says so, so the two cards contradict each other. A CFI could conclude that they may give a commercial student the required instrument hours. This is the same error as QA-P04-1 of 2026-12-23.
- Label: `Only for IR or commercial/ATP instrument training: add CFII`

**P01-1 (not part of these verdicts). E2's summary dates the endorsement instead of the training (ruling a).**
A new endorsement from an instructor whose training was 120 days ago would look sufficient.
- Summary: `Solo needs a make-and-model endorsement from an instructor who gave the training within the 90 days before the flight; an authorized instructor must update the logbook every 90 days after that.`
- Set 61.87 (n): `for the specific make and model aircraft to be flown by an authorized instructor who gave the training within the 90 days preceding the date of the flight`
- Set 61.87 (p)(4): `provided an authorized instructor updates the student's logbook every 90 days thereafter`

### P2

**P10-5. R0a: the medical is shown as a condition of the student certificate, and the practical test is missing (ruling c).**
- Label: `Medical: solo, private flying, checkride in an aircraft`
- Summary: `Solo and private flying need at least third class, unless using BasicMed.`
- Add 61.23 (a)(3)(iii): `When taking a practical test in an aircraft for a recreational pilot, private pilot`
- Edges: remove `["T0","R0a"]`, `["R0a","M0"]`, `["T0","R0h"]`, `["R0h","M0"]`; add `["M0","R0a"]`, `["M0","R0h"]`. Keep `["R0a","FS"]` and `["R0h","FS"]`. Both cards then show under First solo from either start.

**P10-6. G0a: the alternatives read as three duties.** The endorsement is something the provider "may" make, and copies are "in lieu".
- Set 1552.15 (c)(2): `may certify that verification of U.S. citizenship or U.S. nationality occurred by making the following endorsement in both the instructor's and the student's logbooks`
- Set 1552.15 (c)(3): `In lieu of paragraph (c)(1) or (2)` and `may make and retain copies of the documentation`

**P10-7. G0c drops "U.S. Government-sponsored".** The DoD path is for that training, not for any private lesson.
- Set 1552.7 (a)(2): `endorsed by the DoD to receive U.S. Government-sponsored flight training`, `must use the FTSP Portal to confirm that the endorsee's government-issued photo identification matches`, `if the DoD attaché with jurisdiction for the foreign military pilot's country of citizenship has notified TSA through the FTSP Portal`

**P10-8. XC doesn't say when it applies.** 61.93(a)(1) also covers a solo landing at any other airport, however near.
- Label: `Solo cross-country: over 25 NM, or landing elsewhere`

**P10-9. N5's label doesn't say that some airports are closed to student solo** (91.131(b)(2)).
- Label: `Only at Class B airports: training, endorsement; some barred`

**P10-10. R1k's label reads as if the endorsement must be under 2 months old.** The rule dates the training.
- Label: `Practical test endorsement: recent training, weak areas`

**P10-11. R1d, R1i, B6 and B8 drop "with each landing involving a flight in the traffic pattern".** This wording was already on `main`.
- R1d and B6 summary: `Night: over-100 nm cross-country, 10 full-stop pattern takeoffs and landings.`
- R1d, set 61.109 (a)(2)(ii), and B6, set App. B 4(b)(1)(ii)(B): `10 takeoffs and 10 landings to a full stop (with each landing involving a flight in the traffic pattern)`
- R1i label: `Part 61 solo: 50 nm leg, 3 towered pattern landings`
- R1i summary: `One leg over 50 nm straight-line; 3 solo takeoffs and full-stop pattern landings at a towered airport.`
- B8 label: `Part 141 solo: 3 full-stop pattern landings, towered`
- To stay within 200 words: R1c and B5 summary `3 hours each of cross-country, night and instrument.`; M1 summary `Then the private certificate (age 17).`

**P04-2. The summary never mentions the instrument rating** (61.183(c)(2)). R1 has no summary, and M0 lists only the certificate and class rating.
- R1 label: `Instrument rating or privileges on the pilot certificate`
- R1 summary: `An instrument rating, or privileges on the pilot certificate that suit the instructor rating.`
- R1, set 61.183 (c)(2): `An instrument rating, or privileges on that person's pilot certificate`

**P04-3. R3 and R4: logged ground training is missing, and the 24 months appear on only one of the two tests.** 61.185(a) requires ground training from an authorized instructor, with no home-study option. 61.39(a)(1)(i) covers every required knowledge test.
- R3 label: `Fundamentals of instructing: endorsement; test unless exempt`
- R3, add 61.39 (a)(1)(i): `Within the 24-calendar-month period`
- R4 label: `Aeronautical knowledge: logged ground training and test`
- R4 summary: `Log ground training from an authorized instructor; pass the knowledge tests within 24 calendar months before the practical test.`
- R4, add 61.185 (a): `must receive and log ground training from an authorized instructor`

**P04-4. N1 says "spin-capable".** The rule says "certificated for spins".
- Label: `Failed on spins: retest in aircraft certificated for spins`

**P04-5. L6 doesn't show that its paths are alternatives, and drops "first attempt" and the 24-month window.** This was already on `main`.
- Add 61.195 (h)(2), first: `and meet one of the following requirements`
- Set 61.195 (h)(2)(ii): `during the preceding 24 calendar months, at least five applicants`, `at least 80 percent`, `passed that test on their first attempt`

**P04-6. O1's "same eligibility" suggests the requirements are already met.** They apply again for the new rating, including 15 hours PIC in that class (61.191(a), 61.183(j)).
- Summary: `Optional: multiengine instructor rating, meeting the eligibility rules for that rating, such as 15 hours PIC in the category and class; no fundamentals test again.`

**P09-1 (not part of these verdicts). S7's summary dates only the endorsement;** 61.87(o)(3) says "gave the training within the 90-day period".
- Summary: `Night pattern work at, and night navigation near, that airport, within 90 days before the flight, and an endorsement.`

### P3

- **P10-12, T1:** a provider's record rule is the first card a new student sees, and "5 years" has no starting point. Change the kind to `limit`, replace edge `["T1","T0"]` with `["T0","T1"]`, label `Training provider: keep TSA records 5 years after last use`. The app heads that group "Limits once you hold it", which doesn't fit; fix that in the app build.
- **P10-13, R0p:** set 61.87 (c)(1) to `Received and logged flight training` and `appropriate to the make and model of aircraft`.
- **P10-14, R0e:** set 61.93 (c)(3)(ii) to `preflight planning and preparation is correct` and `make the flight safely under the known conditions`.
- **P10-15, N3 label:** `Only within 25 NM, landing practice: training, endorsement`. The current label doesn't mention the training.
- **P10-16, order:** put R1k before R1g, so the endorsement's conditions come before "and test".
- **P10-17, R1b note:** the AC lists evidence of ground training; it doesn't say "authorization". Note: `In a Part 141 course, FAA guidance (AC 61-65K, 10.2) lists the school's graduation certificate, or its statement that the ground school was completed, as evidence of ground training for the knowledge test. The knowledge test itself is still required.`
- **P04-7, R5:** add the span `that is certificated for spins` to 61.183 (i)(1).
- **P04-8, L4 label:** `Limit: multiengine training needs 5 h PIC in make/model`.
- **P04-9:** no card covers a failed test for reasons other than spins (61.49(a)). P10's N6 could be reused.
- **App build:** the "Optional" tag also appears on conditional duties (P10 N6, P04 N1). "Only if" would be accurate.

## Rulings

**a. 61.87(n): the 90 days date the training.**
- "Within the 90 days" directly follows "who gave the training". Where the FAA dates the endorsement, it says so: "the endorsement is dated within the 90-day period" (61.95(a)(2) and (b)(2)).
- The endorsement has its own clock in 61.87(p)(4): it stays current "provided an authorized instructor updates the student's logbook every 90 days thereafter".
- The FAA's guidance is mixed. ¶20.3 repeats the rule. Sample A.5 (night, matching wording in (o)(3)) counts from the training. ¶20.1 says some of these endorsements are valid 90 days "from the date of endorsement". A.6's title ("first 90-calendar-day period") doesn't settle it.
- The rule doesn't say whether each 90-day update needs new training. No card should say either way.
- So P09 S6 is right and P01 E2 is wrong. Use the rule's words, "an instructor who gave the training within the 90 days before the flight", with the 90-day update kept separate. P10 R0c and L1 can stay as they are; P10 FS and P01 E2 need the text above.

**b. 61.93(c)(3): "each cross-country flight" and "known conditions" are right.** Both are the rule's words, and it never says "that day". The date in sample A.10 is the flight's date. AC ¶20.6 also says "each solo cross-country flight". The instructor must also review current and forecast weather (61.93(d)(2)). Leaving that out is acceptable, because it is the instructor's duty.

**c. Yes, the medical card is misleading under the student certificate step.** 61.83 has no medical requirement. 61.23(a)(3)(i) applies "when exercising the privileges", and AC ¶15.2 says the medical rules apply once the certificate has been issued. The error is on the strict side, so it is P2. Move the card to First solo and add the practical test (P10-5).

**d. No, the BasicMed card is not safe as written.** Someone whose last medical was revoked, or whose last application was denied, meets every highlighted condition and is still barred by 61.23(c)(3)(ii) to (iv). "And more" doesn't warn them. It also leaves out the 61.113(i) operating limits and the rule that student limits win any conflict (61.89(d)). Fixed by P10-3.

**e. The fundamentals and knowledge-test wording doesn't conflict with AC ¶9.2.** Neither card says a test centre will ask for an endorsement. The fundamentals endorsement is a condition of the certificate (61.183(d)), so "endorsement" is right on R3. 61.183(f) has no endorsement, and R4 rightly claims none. Never write "endorsement needed to take the test", except for a retest (61.49). The ground training and 24-month gaps are separate (P04-3).

**f. Yes, it can mislead.** Eligibility can expire during training, or earlier than 5 years if permission to stay in the U.S. ends (1552.31(d)(1)(iii)), and training must then stop. A student certificate doesn't prove that any TSA check took place, because 61.83 doesn't mention one. A new provider must check citizens too (1552.7(a)). P10-2 fixes the expiry risk. The same rules apply to later training, so P18, P24 and P04 should get a similar card in a later version.

**g. Yes, A.4 beside 61.87(c) would imply a required endorsement, unless the row says otherwise.** 61.87(c) asks for logged training and the instructor's judgment. The required solo endorsement is in (n) and (p)(4).
- Row text for A.4: `Guidance, not regulation. This rule asks for the training and the instructor's judgment, not a separate endorsement.`
- The same problem applies to A.3 (61.87(b)) and A.46 (61.183(f)), which have no endorsement in the rule, and to A.14, which is one of several options. Store a "the rule requires this endorsement: yes/no" value for each number, and have the compiler require it.

## P10 card by card

"Kept" means the condition is in the label, summary or highlight.

| Card | Rule read | Qualifiers | Result |
|---|---|---|---|
| T0 | 1552.7(a), 1552.3 | Kept: before training, all four groups, valid determination. Dropped: ground training and demo flights are excluded (stricter, fine) | OK |
| T1 | 1552.15(a), (b), (e) | Kept in the highlight: "after expiration or discontinuance of use". Dropped: 1 year for employee training records (not a student matter) | P3 |
| G0 | none | A question; no case is the default | OK |
| G0a | 1552.7(a)(1), 1552.15(c) | Kept: government-issued documents, both logbooks. Dropped: "may", "in lieu of" | **P2** |
| G0b | 1552.31, 1552.17, 1552.51 | Kept: before training, 5 years "unless". Dropped: 30-day or 5-business-day wait, no training after expiry | **P1** |
| G0c | 1552.7(a)(2), 1552.3 | Kept: ID match, attaché notice. Dropped: U.S. Government-sponsored | **P2** |
| M0 | 61.83 | Kept: 16, English. Dropped: glider and balloon age (title says airplane), medical-reason exception to English (stricter) | OK |
| R0f | 61.85 | Kept: acceptable form, authorized person. Dropped: the other offices that may accept it (stricter) | OK |
| R0g | 61.193(b) | Kept: identity, 61.83 eligibility. Dropped: remote pilot wording (not relevant) | OK |
| R0a | 61.23(a)(3) | Kept: third class, BasicMed exception. Dropped: "when exercising the privileges" (from the label), practical test in an aircraft | **P2** |
| R0h | 61.23(c), 61.89(d), 61.113(i) | Kept: license, medical after July 14, 2006, course 24 months, exam 48 months. Dropped: suspended, revoked, withdrawn, denied; operating limits; student limits win | **P1** |
| FS | 61.87(a) to (c), (n), (p) | Kept: authorized instructor, make and model. Dropped: 90 days | **P1** |
| R0b | 61.87(b) | Kept: instructor gives the test and reviews all incorrect answers before solo. Dropped: test topics (in the paragraph) | OK |
| R0p | 61.87(c) | Kept: make and model or similar, authorized instructor. Dropped from the highlight: "received and logged" (FS says "logged") | P3 |
| R0c | 61.87(n) | Kept: specific make and model, authorized instructor who gave the training, 90 days | OK |
| N1 | 61.87(o) | Kept: solo airport, navigation at night nearby, make and model, 90 days. Label says when it applies | OK |
| N2 | 61.95(a), (c) | Kept: that Class B area, ground and flight, 90 days, proficient. Label says when it applies | OK |
| L1 | 61.87(p)(4) | Kept: authorized instructor, every 90 days | OK |
| L2 | 61.89(a), (b) | Kept: passenger, hire, visibility, logbook limits. Dropped: property, business, international, sight of the surface, two-pilot aircraft ("and more"; P09 has them) | OK |
| XC | 61.93(a)(1) | Kept: 25 NM and landing elsewhere, in the highlights only. Dropped from label and summary: when the step applies | **P2** |
| R0t | 61.93(a)(2), (3) | Kept: make and model, authorized instructor, ground and flight. Dropped: pre-solo maneuvers (previous step), logbook limits (R0e, L2) | OK |
| R0d | 61.93(c)(1), (2) | Kept: category from the instructor who trained; specific make and model | OK |
| R0e | 61.93(c)(3), (d) | Kept: each flight, planning review, known conditions, limits met. Dropped: planning "is correct" | P3 |
| N3 | 61.93(b)(1) | Kept: 25 NM from the training airport, both directions, solo endorsement, proficient, landings only. Dropped from the label: training | P3 |
| N4 | 61.93(b)(2) | Kept: repeated specific flights, 50 NM, both directions, (c) endorsements still needed. Dropped: pattern work at the airports used (in the paragraph) | OK |
| N5 | 61.95(b), 91.131(b) | Kept: specific airport, 90 days, proficient, listed airports (highlight). Dropped from the label: some airports barred | **P2** |
| M1 | 61.103(a) | Kept: 17. Dropped: 61.103(j), hold a student certificate (step 2) | OK |
| R1h | 61.109(a), (k) | Kept: 40, 20, 10, authorized instructor. Dropped: simulator credit (stricter) | OK |
| B1 | App. B 4(a)(1), 4(b)(1) | Kept: 35, 20, certificated instructor | OK |
| B2 | App. B 3(a)(1) | Kept: 35 hours | OK |
| B3 | App. B 4(b)(1)(iv) | Kept: 3 hours, 60 days, single-engine | OK |
| B4 | 61.71(a) | Kept: presents the certificate, passes within 60 days of graduating | OK |
| B5 | App. B 4(b)(1)(i) to (iii) | Kept: 3 hours each. Dropped: 61.111 small-island exception (stricter) | OK |
| B6 | App. B 4(b)(1)(ii) | Kept: over 100 nm, 10 full stop. Dropped: each landing with a traffic pattern | **P2** |
| B7 | App. B 5(a)(1) | Kept: 5 hours, 100 nm, three points, over 50 nm straight line | OK |
| B8 | App. B 5(a)(2) | Kept: three, full stop, towered. Dropped: traffic pattern | **P2** |
| R1a | 61.105(a) | Kept: log training or complete home study, authorized instructor | OK |
| R1b | 61.103(d), (e), 61.35, 61.39(a)(1)(i) | Kept: endorsement, 24 calendar months. The month the test is completed is in the paragraph | OK; note P3 |
| R1c | 61.109(a)(1) to (3) | Kept: 3 hours each. Dropped: "single-engine" for cross-country (title says it) | OK |
| R1d | 61.109(a)(2), 61.110 | Kept: over 100 nm, 10 full stop, Alaska note. Dropped: traffic pattern | **P2** |
| R1e | 61.109(a)(5)(i), (ii) | Kept: 10, 5, 150 nm, three full-stop points | OK |
| R1i | 61.109(a)(5)(ii), (iii) | Kept: over 50 nm straight line, towered, full stop. Dropped: traffic pattern | **P2** |
| R1f | 61.109(a)(4) | Kept: 3 hours, authorized instructor, 2 calendar months | OK |
| R1g | 61.103(f), (h), 61.107(a) | Kept: training, endorsement, prepared, authorized instructor | OK; order P3 |
| R1k | 61.39(a)(6), (f) | Kept: "if required by this part", 2 calendar months, weak areas. The label dates the wrong thing | **P2** |
| N6 | 61.49(a) | Kept: training, proficient, endorsement from the instructor who trained. Label says when it applies | OK |

## P04 card by card

| Card | Rule read | Qualifiers | Result |
|---|---|---|---|
| M0 | 61.183(a) to (c) | Kept: 18, commercial or ATP, category and class. Dropped: English (commercial and ATP eligibility already requires it) | OK with P04-2 |
| R1 | 61.183(c)(2) | Dropped: "or privileges" (stricter), and the rating is missing from the summary | **P2** |
| R2b | 61.23(a)(3)(iii) | Kept: in an aircraft, at least third class, BasicMed note | OK |
| R2 | 61.23(a)(3)(ii), (b)(7) | Kept: only as PIC or required crew, BasicMed note | OK |
| R3 | 61.183(d), (e), 61.185(b), 61.39(a)(1) | Kept: endorsement, test, "unless the applicant". Dropped: exemption (from the label), 24 months | **P2** |
| R4 | 61.183(f), 61.185(a), 61.39(a)(1) | Kept: 24 calendar months. Dropped: logged ground training | **P2** |
| R5 | 61.183(i)(1) | Kept: authorized instructor, all four spin items. Dropped: aircraft certificated for spins | P3 |
| R5s | 61.183(i)(2) | Kept: "may accept", spin retest exception | OK |
| R6 | 61.183(j) | Kept: 15 hours PIC, category and class | OK |
| R7 | 61.183(g), (h), 61.187(a), 61.39(a)(6) | Kept: training within 2 calendar months, prepared, weak areas, authorized instructor | OK |
| N1 | 61.49(b) | Kept: category, demonstrate to the examiner, (a) still applies. Changed: "certificated for spins" became "spin-capable" | **P2** |
| L1 | 61.195(a) | Kept: any 24 consecutive hours, 8 hours | OK |
| L2 | 61.195(b), (e) | Kept: ratings on both certificates. Dropped: type rating aircraft (outside this pathway) | OK |
| L3 | 61.195(c) | Kept: all three kinds of instrument training. Dropped: category and class condition (L2) | OK |
| L9x | 61.195(l) | Kept: airplane, category and class rating, "other" training only | OK |
| L4 | 61.195(f) | Kept: 5 hours PIC, specific make and model. Dropped from the label: PIC | P3 |
| L5 | 61.195(d)(1) | Kept: that student, training given, prepared | OK |
| L6 | 61.195(h)(2), (3) | Kept: 24 months, 200 hours, five applicants, 80 percent. Dropped: "one of", first attempt, preceding 24 months | **P2** |
| L7 | 61.189(a), (c) | Kept: each person, at least 3 years | OK |
| L8 | 61.195(i) | Kept | OK |
| O1 | 61.191, 61.183(c)(2)(ii), (j) | Kept: no fundamentals test. Dropped: requirements "that apply to the rating sought". Label says when it applies | **P2** |
| O2 | 61.191, 61.183(c)(2)(iv), 61.195(c) | Label contradicts 61.195(c) | **P1** |
| F1 | App. F 3(a)(1), 4(a)(1) | Kept: 40 and 25 hours, initial issuance, airplane | OK |
| F2 | 61.71(a) | Kept: certificate, 60 days, knowledge tests still apply | OK |

## Step order

- As submitted, P10's order works for a real student except T1 (first card shown), the medical cards (one step early) and R1k (after "and test"). The changes above fix all three.
- P04's order is fine.

## Not verified

- The app itself: no build or simulator run, so no PDF page count (cap 4 pages; these fixes add highlights), layout, VoiceOver or old-build check.
- Whether TSA applies the waiting period to every kind of training event. The text of 1552.51(e) has no exception other than (f).
- How the FAA reads 61.87(n) in practice. I found no legal interpretation and didn't search for one; the guidance quoted in ruling a is mixed.
- P26, P18 and P24 were not reviewed. In P01 and P09 I read only the 90-day solo wording closely.
- No flight instructor has reviewed this.
