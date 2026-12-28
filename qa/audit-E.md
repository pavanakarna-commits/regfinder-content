# Audit E: P27 to P34, legal text of the live charts

- **QA:** studio QA (qa-engineer agent). I wrote none of this content.
- **Date:** 2026-12-28. **Content:** `main` @ `8d86354`. **Pack:** 21, opened read-only.
- **Scope:** every card, summary, note and decision in P27, P28, P29, P30, P31, P32, P33 and P34. Earlier sign-offs were not relied on.
- **Severity:** P1 = could lead someone to break a rule or believe they qualify when they don't. P2 = incomplete in a way that matters. P3 = wording, or a condition already clear in the card's own highlight, summary or note.
- `check` blocks and pathways are untouched. No build or simulator was run.

## Result

| Pathway | Decision | P1 | P2 | P3 |
|---|---|---|---|---|
| P27 v3, military helicopter to airline | **FAIL** | 2 | 4 | 6 |
| P28 v6, ATP and restricted ATP | **FAIL** | 1 | 3 | 2 |
| P29 v3, airline pilot qualification | **PASS** | 0 | 2 | 4 |
| P30 v3, military to FAA certificates | **PASS** | 0 | 1 | 2 |
| P31 v3, foreign license to U.S. private | **PASS** | 0 | 0 | 1 |
| P32 v4, Part 135 PIC minimums | **FAIL** | 1 | 0 | 1 |
| P33 v4, sport pilot and sport instructor | **FAIL** | 2 | 7 | 1 |
| P34 v2, Part 107 | **PASS** | 0 | 0 | 2 |

E-7 is counted in both P27 and P28, and E-9 in both P28 and P33. That makes 6 P1, 15 separate P2 and 19 P3 findings by pathway. A PASS means no P1, for this commit only.

## Mechanics

| Check | Result |
|---|---|
| Highlights in the eight files (331), own script | Each is exact, unique (or has an occurrence number) and in an active section |
| Compiler, all 35 pathways, as published | 0 errors |
| Pack 21 against the eCFR (Title 14 issue of 12/11/2026, Title 49 of 12/22/2026), every section these charts cite and the extra ones used here | All pack paragraphs are in the eCFR. Tables were read in the pack but not compared by script |
| All replacements in the appendix, applied together to a scratch copy | 0 errors, no label over 60 characters. Summary words: P27 194, P28 200, P29 184, P30 197, P31 190, P32 191, P33 200, P34 164 (cap 200) |

The scratch folder was shared with other reviewers, and one of them ran my patch script there by accident. I moved my scripts to a separate folder, rebuilt the scratch copy from the unchanged branch and compiled again. The results above are from that second run.

## P1 findings

Exact replacements for every finding are in the appendix, by card.

**E-1. P32 `A2`: "helicopters need one only for VFR over-the-top" is wrong for air ambulance flights.** 135.603 requires the pilot in command of any helicopter air ambulance operation to meet 135.243 **and** hold a helicopter instrument rating, or an ATP not limited to VFR. It applies under VFR too. The card states the opposite, and nothing on the chart cites 135.603.

**E-2. P28 `RA2`: the degree route doesn't say which training must be in the school's course.** 61.160(b)(3) and (c)(3) require the **commercial certificate and the instrument rating**, with both the ground and the flight training, to come from the approved Part 141 curriculum. The card says only "trained in its approved course" and highlights only the flight training. A graduate who earned the instrument rating under Part 61 could believe that 1,000 hours is enough. "60 credits" also drops "aviation and aviation-related".

**E-3. P33 `M2`: nothing says a sport instructor may teach only toward sport privileges.** The highlight of 61.413(a) stops at "to issue endorsements", just before "related to:" and the list that limits it. `K1` then names only the aircraft as a limit. The limits in 61.316 now allow four-seat airplanes, so a sport instructor could believe they may train and endorse a private pilot applicant.

**E-4. P33 `L4`: the label says "endorsements" and drops the training.** 61.327(a) and (b) each require logged ground **and** flight training plus an endorsement. The card cites only 61.315(c)(14), which doesn't mention training. This is the same error as review B's B-3.

**E-5. P27 `M8c`: military credit drops "as pilot in command".** 121.436(c)(1) credits only time "As pilot in command". The highlight starts after those words, and the label and summary don't say it. A military copilot could count up to 500 hours that don't qualify. P29 `Q4` has it right.

**E-6. P27 `M1`: the military route leaves out who is excluded.** 61.73(a) bars anyone removed from flying status for lack of proficiency or an aircraft-related disciplinary action. The card doesn't say so. The chart mentions the bar only at `M5a`, for the restricted ATP, which suggests that it doesn't apply here. The military check or 10 hours (61.73(b)(3)) and the instrument record (61.73(d)(2)) are missing too. P30 has all of these.

## P2 findings

**E-7. P27 `M3b` and P28 `F2`: second-in-command time drops "under the supervision of a pilot in command"** (61.159(a)(5)). As written, any leg flown from the right seat seems to count toward the 250 hours.

**E-8. P28 `MA`: two errors in one sentence.** "Large airplanes need a type rating" leaves out turbojets of any size (61.31(a)(2)). "Practical test in instrument conditions" cites 61.157(b)(3), which covers tests that include a type rating, not every ATP test.

**E-9. P28 and P33: no TSA rule for people who aren't U.S. citizens or nationals.** 49 CFR 1552.7, 1552.31 and 1552.51 apply to sport pilot flight training, and to the simulator part of the ATP training program (1552.3 counts aircraft simulators). P33 starts from "Nothing" and never mentions it. The proposed note is the one already used in the zero-to-hero P18, P24 and P04.

**E-10. P27 `M2b`: the multiengine experience list is incomplete and doesn't say it is for multiengine.** Missing: 250 hours total, 100 hours PIC, 10 hours in a complex or turbine airplane, the two 2-hour cross-countries, 3 hours of test preparation within 2 calendar months, and 5 hours of night VFR.

**E-11. P27 `M3` and `M3r`: the practical test and endorsement are missing, and a time limit is cut off.** The summary says only that no knowledge test is needed. The highlight on the 3 hours stops before "within 2 calendar months before the date of the practical test". The cross-country highlight stops before "under instrument flight rules".

**E-12. P27 `M8a`: lifting the restriction leaves out 1,500 hours total.** The card shows 500 cross-country and age 23. A pilot at 750 hours needs 1,500 as well (61.160(g), 61.159(a)).

**E-13. P29 `Q8`: the first-class duration is given "for PIC" only.** The 61.23(d) table applies the same 6 months to first officers aged 60 or over, and to first officers aged 40 or over on flag or supplemental crews of three or more. `Q6` says they need first class; nothing says it lasts 6 months.

**E-14. P29 `Q9`: "New pilots" is too narrow.** 121.434(a) applies to each airplane type and crew position, so upgrades and transitions count too. The supervising check pilot is also missing.

**E-15. P30 `M3`: the type rating leaves out the check or 10 hours in that type** (61.73(b)(3)). From the "FAA commercial" start, the card that covers it (`G1`) is hidden, so a comparable civilian type looks sufficient.

**E-16. P33 `R2`: the driver's license conditions are too vague to act on.** The summary says "FAA medical record". It should say that a denied application, or a suspended, revoked or withdrawn medical or special issuance, rules the license out (61.23(c)(2)(ii), (iii)). The highlight "suspended or revoked" also stops before the special issuance.

**E-17. P33 `R3`: ground training and the 24-month limit are missing.** 61.309 requires logged ground training or a home-study course. 61.39(a)(1)(i) limits the knowledge test to 24 calendar months.

**E-18. P33 `R4`: four of the airplane experience items are missing or cut short.** Missing: 2 hours of cross-country training, 10 full-stop takeoffs and landings, and the 25 nm segment. The 2 hours of test preparation have lost "within the preceding 2 calendar months".

**E-19. P33 `C2`: logged ground training and the test endorsement are missing.** 61.407(a) and (b) require ground training from an authorized instructor, 61.405(a) requires the endorsement, and the 24 calendar months apply here too.

**E-20. P33 `C4`: 15 of the PIC hours must be in a sport-eligible airplane.** The highlight stops just before "that is an aircraft meeting the performance limits and design requirements" (61.411). Hours in an airplane outside 61.316 would look as if they count.

**E-21. P33 `K2`: three of the instructor's own endorsements are missing.** 61.415(f), (g) and (l) also cover airplane speed, retractable gear and manual controllable-pitch propellers.

## P3 findings

| Card | Finding |
|---|---|
| P27 `M5a` | Summary drops "U.S."; the highlight has it |
| P27 `M5a4` | Shows only honorable discharge; a pilot still serving also qualifies |
| P27 `M5b` | Doesn't give age 21 for the 1,500-hour restricted ATP |
| P27 `M6` | No highlight shows the class of medical |
| P27 `M7`, P29 `Q5` | The age 65 highlight has no "No pilot may serve" |
| P27 `M7r`, P28 `RA4`, P29 `Q2` | "Three-pilot" should be "three or more", on flag or supplemental flights |
| P28 `RA` | The exclusion and the pilot training record are only in the note |
| P29 `Q3` | "such as" could suggest that any 1,000 hours count |
| P29 `Q4` | "as pilot in command" isn't highlighted; it is the operation that must need two pilots, not the aircraft |
| P30 `M2`, `M4` | "and class" is missing |
| P31 `R5` | The highlight stops before the signature requirement |
| P32 `A2`, `A3` | "type rating, if required" isn't shown |
| P33 `E1` | Label drops the training; the highlight has it |
| P34 `A0` | "Small" isn't defined (under 55 pounds, 107.3) |
| P34 `L3` | A certificate holder who isn't current also needs supervision (107.12(a)(1)) |

## Rule changes and dates

- **Sport pilot (MOSAIC):** the charts match the current text: 59 knots VS1 and 4 seats for airplanes, night flying with training and a medical or BasicMed, and the gear and propeller endorsements. The Part 61 changes took effect October 22, 2025, 61.325 changed again on April 22, 2026, and 61.411 and 61.415 on November 23, 2026. `K1` uses the November text (aircraft meeting 61.316, no longer "light-sport aircraft").
- **Part 107:** recency is recurrent training, not a recurrent test, and the charts say so. The April 6, 2021 transition in 107.65(d) no longer affects anyone, because 24 calendar months have passed.
- **ATP knowledge test:** the 60-month validity is correct for people who complete the training program.
- **Helicopter time (P27):** the notes on `M5a`, `M5a3` and `M3r` match the rule text and the research memo. They rightly say that no FAA interpretation settles the question for helicopter graduates.

## Card by card

"OK" means every condition that matters is in the label, summary, highlight or note, for this exact case.

**P27**

| Card | Rule read | Result |
|---|---|---|
| M1 | 61.73 (a)(1), (b)(2), (d)(1), (h)(2) | **P1** E-6 |
| M1b | 61.73 (b)(3)(ii) | OK; the other option, a military check in the category, also needs airplane flying |
| M2 | 61.63 (b)(1), (b)(3), (b)(4) | OK; endorsement is on M2b |
| M2b | 61.129 (b)(1), (b)(2)(i), (b)(2)(ii), (b)(3), (b)(4), (b)(4)(i); 61.63 (b)(2) | **P2** E-10 |
| M2c | 61.31 (d)(1); 61.51 (e)(1)(i) | OK |
| M3 | 61.65 (a)(7), (d)(1) | **P2** E-11 |
| M3r | 61.65 (d)(2), (d)(2)(i), (d)(2)(ii), (d)(2)(ii)(A) | **P2** E-11; note OK |
| M3b | 61.159 (a)(5), (a)(3), (a)(5)(ii) | **P2** E-7 |
| M3c | 61.159 (a)(5)(i)(A), (a)(5)(i)(B) | OK |
| M4 | 61.153 (e); 61.35 (a)(2); 61.39 (a)(1)(ii) | OK |
| M4r | 61.156 (a), (b); 61.35 (a)(3)(iii)(B) | OK |
| G5 | none | OK; both routes covered, no default |
| M5a | 61.160 (a), (a)(2) | P3; note OK |
| M5a2 | 61.160 (e); 61.153 (a)(2) | OK |
| M5a3 | 61.159 (a)(2), (a)(4), (a)(4)(iii); 61.1 (b) | OK; note OK |
| M5a4 | 61.39 (d)(2); 61.160 (a)(1), (g) | P3 |
| M5b | 61.160 (f); 61.159 (a), (a)(1); 61.153 (a)(1) | P3 |
| MA | 61.157 (b)(3); 61.31 (a); 61.153 (d)(1) | OK |
| M6 | 61.23 (a)(2)(i), (a)(1)(ii), (a)(1)(iii) | P3 |
| M7 | 121.436 (b); 121.383 (e) | P3 |
| M7r | 61.167 (b)(2) | P3 |
| X1 | none | OK |
| M8a | 61.160 (g); 61.159 (a)(1); 61.153 (a)(1) | **P2** E-12 |
| M8b | 121.436 (a)(1), (a)(3), (a)(2), (a)(3)(i) | OK; other ways to earn the 1,000 hours left out (stricter) |
| M8m | 61.23 (a)(1), (a)(1)(i) | OK |
| M8c | 121.436 (c), (c)(1), (c)(2) | **P1** E-5 |

**P28**

| Card | Rule read | Result |
|---|---|---|
| M0 | 61.153 (d)(1) | OK; TSA note missing, **P2** E-9 |
| R1 | 61.153 (e) | OK |
| R2 | 61.156 (a), (b), (b)(1) | OK |
| R3 | 61.153 (g); 61.39 (a)(1)(ii) | OK |
| G | none | OK; degree route shows in the Part 141 view only, which is right |
| F1 | 61.153 (a)(1); 61.159 (a) | OK |
| F2 | 61.159 (a)(3), (a)(4), (a)(5), (a)(5)(i)(A), (a)(5)(i)(B) | **P2** E-7 |
| F3 | 61.159 (a)(1), (a)(2); 61.160 (e) | OK |
| RA | 61.153 (a)(2); 61.160 (a), (f) | P3; note OK |
| RA2 | 61.160 (b), (b)(1), (b)(2), (b)(3)(ii), (c), (c)(1), (c)(2), (d) | **P1** E-2 |
| RA3 | 61.160 (e) | OK |
| RA4 | 61.167 (b)(1), (b)(2); 61.160 (g) | P3 |
| MA | 61.157 (b)(3); 61.153 (h); 61.31 (a), (a)(1) | **P2** E-8 |

**P29**

| Card | Rule read | Result |
|---|---|---|
| G | none | OK |
| Q1 | 121.436 (b) | OK |
| Q2 | 61.167 (b)(1), (b)(2) | P3 |
| Q3 | 121.436 (a)(1), (a)(2), (a)(3), (a)(3)(i) | P3 |
| Q4 | 121.436 (c), (c)(1), (c)(2) | P3 |
| Q5 | 121.383 (e) | P3 |
| Q6 | 61.23 (a)(2), (a)(2)(i), (a)(1)(ii), (a)(1)(iii) | OK |
| Q7 | 61.23 (a)(1), (a)(1)(i), (a)(1)(iii) | OK |
| Q8 | 61.23 (d) | **P2** E-13 |
| Q9 | 121.434 (a), (g), (g)(1) | **P2** E-14 |

**P30**

| Card | Rule read | Result |
|---|---|---|
| M0 | 61.73 (a) | OK |
| R1 | 61.73 (a) | OK |
| R2 | 61.73 (b)(1), (h)(1), (h)(2), (h)(3) | OK |
| R3 | 61.73 (b)(2) | OK |
| G1 | none | OK; matches the two options in 61.73(b)(3) |
| R4a | 61.73 (b)(3)(i) | OK |
| R4b | 61.73 (b)(3)(ii) | OK |
| M1 | 61.73 (a), (a)(1) | OK |
| L1 | 61.23 (a)(2), (a)(2)(ii) | OK |
| M2 | 61.73 (a)(2), (d)(1), (d)(2) | P3 |
| M3 | 61.73 (a)(3), (e) | **P2** E-15 |
| M4 | 61.73 (g), (g)(1), (g)(2) | P3 |
| R5 | 61.73 (g)(3)(i) | OK; note OK |
| R6 | 61.73 (g)(3)(ii), (g)(3)(iii), (g)(3)(iv) | OK |

**P31**

| Card | Rule read | Result |
|---|---|---|
| M0 | 61.75 (a) | OK |
| R1 | 61.75 (b)(2) | OK |
| R2 | 61.75 (b)(3) | OK |
| R3 | 61.75 (b)(4) | OK |
| R4 | 61.75 (b)(5) | OK; medical exception left out (stricter) |
| R5 | 61.75 (f) | P3 |
| X1 | none | OK |
| M1 | 61.75 (b) | OK |
| L1 | 61.75 (c), (e)(2) | OK |
| L2 | 61.75 (g), (e)(3) | OK; note OK |
| L3 | 61.56 (c), (c)(1) | OK |
| L4 | 61.3 (c)(1), (c)(2)(xi) | OK |
| M2 | 61.75 (d), (d)(1), (d)(2) | OK; English is on R4 |

**P32**

| Card | Rule read | Result |
|---|---|---|
| G | none | OK for airplanes and helicopters; powered-lift is outside the title |
| A1 | 135.243 (a), (a)(1), (a)(2) | OK |
| A2 | 135.243 (b)(1), (b)(2), (b)(3), (b)(4) | **P1** E-1; P3; note OK |
| A3 | 135.243 (c)(1), (c)(2), (c)(3), (c)(4) | P3 |
| L1 | 135.243 (d), (d)(1), (d)(3), (d)(4), (d)(6) | OK; says every listed condition is needed |
| L2 | 61.167 (b), (b)(1) | OK |
| R1 | 135.244 (a), (a)(1), (a)(2), (a)(3), (a)(4) | OK |
| R2 | 135.244 (b)(3), (b)(4) | OK |

**P33**

| Card | Rule read | Result |
|---|---|---|
| M0 | 61.83 (a), (c) | OK; TSA note missing, **P2** E-9 |
| R1 | 61.305 (a), (b) | OK |
| R2 | 61.23 (c)(1), (c)(1)(i), (c)(1)(ii), (c)(2)(i), (c)(2)(ii), (c)(2)(iii), (c)(2)(iv) | **P2** E-16 |
| R3 | 61.307 (a), (b) | **P2** E-17 |
| R4 | 61.313 (a) | **P2** E-18 |
| M1 | 61.317 text | OK; shortened only to make room |
| L1 | 61.316 (a), (a)(1), (a)(2), (b) | OK; note OK; shortened only to make room |
| L2 | 61.315 (c)(4), (c)(2), (c)(3), (b) | OK |
| L3 | 61.315 (c)(5), (c)(6), (c)(11), (c)(12) | OK; shortened only to make room |
| L4 | 61.315 (c)(14)(i), (c)(14)(ii) | **P1** E-4 |
| E1 | 61.325 text, (b) | P3 |
| E2 | 61.329 (a), (a)(1), (a)(2), (b), (c) | OK |
| C1 | 61.403 (a), (b), (c) | OK |
| C2 | 61.405 (a)(1), (a)(2); 61.407 (c)(1) | **P2** E-19 |
| C3 | 61.405 (b)(1)(i), (b)(1)(ii) | OK |
| C4 | 61.411 text | **P2** E-20 |
| M2 | 61.413 (a), (d); 61.417 text | **P1** E-3 |
| K1 | 61.415 text, (c), (k) | OK; shortened only to make room |
| K2 | 61.415 (e), (n) | **P2** E-21 |

**P34**

| Card | Rule read | Result |
|---|---|---|
| A0 | 107.1 (a), (b)(2) | P3 |
| X1 | none | OK |
| R1 | 107.61 (a), (b), (c) | OK |
| R2 | 107.61 text; 107.57 (a)(1), (b); 107.59 (a) | OK |
| G | none | OK; both routes in 107.61(d) |
| K1 | 107.61 (d)(1); 107.63 (a)(1) | OK |
| K2 | 107.61 (d)(2); 107.63 (b)(1) | OK |
| M1 | 107.12 (b); 107.63 text | OK |
| L1 | 107.64 (a) | OK |
| L2 | 107.65 text, (a), (b), (c) | OK |
| L3 | 107.12 (a)(2) | P3 |

## Not verified

- The app: no build, simulator, PDF page count, VoiceOver or old-build check. The fixes add many highlights to P27, P28 and P33, so measure their PDFs before release.
- FAA interpretations. I did no new search. Open points: helicopter graduates under 61.160(a), the night hours in 135.243(b)(2), and a lapsed foreign license under 61.75. The existing notes say these are unsettled.
- Whether TSA treats a flight review as recurrent training. This matters for P31, whose readers mostly aren't U.S. citizens. If it does, P31 needs a TSA note.
- What TSA does in practice for the ATP training program. The finding rests on the definitions in 1552.3.
- Other Part 135 operating limits on pilots, such as recent experience and checks. The P32 title covers PIC minimums only.
- No flight instructor, airline or Part 135 pilot has reviewed this.

## Appendix: exact replacements

"Set" replaces the highlights on that paragraph. "Add" adds a citation. Everything not listed stays. Section numbers are 14 CFR unless shown otherwise.

**P27 `M1`**

- Summary: `U.S. military pilots not removed from flying status for proficiency or discipline can apply, for the category they flew, with military records and checks and the military competency knowledge test.`
- Set 61.73 (d)(1): `instrument proficiency check in the U.S. Armed Forces in the aircraft category for the instrument rating sought`
- Add 61.73 (a): `Except for a person who has been removed from flying status for lack of proficiency or because of a disciplinary action involving aircraft operations`
- Add 61.73 (b)(3): `official U.S. military records that show compliance with one of the following requirements`
- Add 61.73 (d)(2): `instrument pilot qualified by the U.S. Armed Forces to conduct instrument flying on Federal airways`

**P27 `M2b`**

- Label: `Multiengine: 250 h total, 50 h airplane PIC, training`
- Add 61.129 (b): `must log at least 250 hours of flight time as a pilot`
- Add 61.129 (b)(2): `100 hours of pilot-in-command flight time`
- Add 61.129 (b)(3)(ii): `10 hours of training in a multiengine complex or turbine-powered airplane`
- Add 61.129 (b)(3)(iii): `One 2-hour cross country flight in a multiengine airplane in daytime conditions`
- Add 61.129 (b)(3)(iv): `One 2-hour cross country flight in a multiengine airplane in nighttime conditions`
- Add 61.129 (b)(3)(v): `Three hours in a multiengine airplane`, `within the preceding 2 calendar months`
- Add 61.129 (b)(4)(ii): `5 hours in night VFR conditions with 10 takeoffs and 10 landings`

**P27 `M3`**

- Summary: `Then instrument-airplane: training, endorsement and a practical test, but no new knowledge test if you hold an instrument rating.`
- Add 61.65 (a)(6): `Receive a logbook or training record endorsement from an authorized instructor`
- Add 61.65 (a)(8): `Pass the required practical test`

**P27 `M3r`**

- Set 61.65 (d)(2)(i): `Three hours of instrument flight training`, `in an airplane`, `within 2 calendar months before the date of the practical test`
- Set 61.65 (d)(2)(ii): `including one cross country flight in an airplane with an authorized instructor, that is performed under instrument flight rules`

**P27 `M3b`**

- Summary: `Build 250 airplane hours as pilot in command (or as second in command performing those duties under a pilot in command's supervision) and 50 in the class.`
- Set 61.159 (a)(5): `250 hours of flight time in an airplane as a pilot in command`, `performing the duties of pilot in command while under the supervision`

**P27 `M5a`**

- Summary: `A U.S. military pilot training graduate not removed from flying status for proficiency or discipline may apply for a restricted ATP at 750 hours.`

**P27 `M5a4`**

- Set 61.160 (a)(1): `honorably discharged from the U.S. Armed Forces`, `or an official U.S. Armed Forces record that shows the pilot is currently serving`

**P27 `M5b`**

- Summary: `The full ATP needs 1,500 hours, 500 of them cross-country, and age 23. The restricted ATP on this route needs 1,500 hours, 200 cross-country, and age 21.`
- Add 61.153 (a)(2): `be at least 21 years of age`

**P27 `M6`**

- Add 61.23 (a)(2): `at least a second class medical certificate`
- Add 61.23 (a)(1): `first-class medical certificate`

**P27 `M7`**

- Set 121.383 (e): `No pilot may serve as a pilot in operations under this part if that person has reached his or her 65th birthday`

**P27 `M7r`**

- Label: `Restricted ATP: no SIC on crews of three or more pilots`
- Set 61.167 (b)(2): `Serve as second in command in flag or supplemental operations in part 121 of this chapter requiring three or more pilots`

**P27 `M8a`**

- Label: `Lift the restriction: 1,500 h, 500 h cross-country, age 23`
- Add 61.159 (a): `must have at least 1,500 hours of total time as a pilot`

**P27 `M8c`**

- Label: `Military credit: 500 h, only as PIC, never in helicopters`
- Summary: `A captain needs 1,000 hours; up to 500 military hours count, only as pilot in command of multiengine turbine airplanes or powered-lift in operations requiring more than one pilot. Helicopter time earns none.`
- Set 121.436 (c)(1): `As pilot in command in a multiengine, turbine-powered, fixed-wing airplane or powered-lift aircraft`

**P28 `F2`**

- Summary: `Both routes: 50 hours in the class, 75 instrument, 250 airplane PIC (or SIC doing PIC duties under a PIC's supervision), including 100 cross-country and 25 night.`
- Set 61.159 (a)(5): `250 hours of flight time in an airplane as a pilot in command`, `performing the duties of pilot in command while under the supervision`

**P28 `RA`**

- Set 61.160 (a): `Except for a person who has been removed from flying status for lack of proficiency or because of a disciplinary action involving aircraft operations`, `a U.S. military pilot or former U.S. military pilot may apply`, `with a minimum of 750 hours of total time as a pilot`
- Add 61.160 (a)(2): `graduated from a U.S. Armed Forces undergraduate pilot training school`

**P28 `RA2`**

- Label: `Degree route: commercial + IR in the school's courses`
- Summary: `Aviation-degree graduates of an authorized school who did the ground and flight training for their commercial certificate and instrument rating in its approved courses: 1,000 hours (bachelor's, 60 aviation credits) or 1,250 (associate's or bachelor's with at least 30).`
- Set 61.160 (b)(3)(ii): `The required flight training was completed as part of an approved part 141 curriculum`, `or at a part 141 pilot school that has a training agreement`
- Add 61.160 (b)(3): `Holds a commercial pilot certificate with an airplane category and instrument rating if`
- Add 61.160 (b)(3)(i): `The required ground training was completed as part of an approved part 141 curriculum`
- Add 61.160 (c)(3): `Holds a commercial pilot certificate with an airplane category and instrument rating if`
- Add 61.160 (c)(3)(i): `The required ground training was completed as part of an approved part 141 curriculum`
- Add 61.160 (c)(3)(ii): `The required flight training was completed as part of an approved part 141 curriculum`

**P28 `RA4`**

- Summary: `Restricted: no PIC in airline or certain fractional and charter operations, and no SIC on flag or supplemental crews of three or more pilots, until you meet the full ATP age and experience requirements.`
- Set 61.167 (b)(2): `Serve as second in command in flag or supplemental operations in part 121 of this chapter requiring three or more pilots`

**P28 `MA`**

- Summary: `Pass the practical test, in instrument conditions when a type rating is included. Acting as PIC of a large or turbojet airplane needs a type rating.`
- Set 61.31 (a): `acts as a pilot in command`, `must hold a type rating for that aircraft`
- Add 61.157 (b): `applies for a type rating to be concurrently completed with an airline transport pilot certificate`
- Add 61.31 (a)(2): `Turbojet-powered airplanes.`

**P28 `M0`** (new note, kind `interpretation`)

- `If you aren't a U.S. citizen, U.S. national or DoD endorsee, TSA rules apply to this training too: a valid TSA Determination of Eligibility, notice to TSA by the training provider, and a waiting period before training starts. You can't train after the eligibility expires (49 CFR 1552.7, 1552.31, 1552.51). TSA decides eligibility, so ask TSA first.`

**P29 `Q2`**

- Summary: `A restricted ATP can't be PIC in these operations or SIC on flag or supplemental crews of three or more pilots.`
- Set 61.167 (b)(2): `Serve as second in command in flag or supplemental operations in part 121 of this chapter requiring three or more pilots`

**P29 `Q3`**

- Summary: `A captain needs an unrestricted ATP, a type rating and 1,000 hours in the listed airline, fractional or charter roles, such as Part 121 SIC time.`

**P29 `Q4`**

- Summary: `Up to 500 military PIC hours may count, in multiengine turbine fixed-wing airplanes or powered-lift aircraft, in operations requiring more than one pilot.`
- Set 121.436 (c)(1): `As pilot in command in a multiengine, turbine-powered, fixed-wing airplane or powered-lift aircraft`

**P29 `Q5`**

- Set 121.383 (e): `No pilot may serve as a pilot in operations under this part if that person has reached his or her 65th birthday`

**P29 `Q8`**

- Label: `First class lasts 12 months, or 6 if 40+ at the exam`
- Summary: `Where first class is required, it lasts 12 calendar months if you were under 40 at the exam, otherwise 6.`
- Add or replace, so that one citation of this paragraph reads 61.23 (d): `for a pilot flightcrew member in part 121 operations who has reached his or her 60th birthday`

**P29 `Q9`**

- Summary: `On each new airplane type or crew position, pilots complete operating experience under a check pilot and, with listed exceptions, 100 hours of line flying within 120 days of the type rating test or proficiency check.`
- Set 121.434 (a): `on that type airplane and in that crewmember position, the operating experience, operating cycles, and the line operating flight time for consolidation of knowledge and skills`
- Add 121.434 (c)(2): `under the supervision of an appropriately qualified check pilot`
- Add 121.434 (g)(2): `A § 121.441 proficiency check.`

**P30 `M2`**

- Set 61.73 (d)(2): `instrument pilot qualified by the U.S. Armed Forces to conduct instrument flying on Federal airways in that aircraft category and class`

**P30 `M3`**

- Summary: `A type rating needs a military pilot and instrument proficiency check, or 10 hours as a military pilot, in that type, and the type must have a comparable civilian type designation.`
- Add 61.73 (b)(3)(i): `military pilot and instrument proficiency check in a military aircraft of the kind of aircraft category, class, and type`
- Add 61.73 (b)(3)(ii): `logging 10 hours of pilot time as a military pilot`, `category, class, and type`

**P30 `M4`**

- Summary: `Current or former military instructor pilots and pilot examiners who hold a commercial (or ATP) for that category and class, and an instrument rating, can apply for a flight instructor certificate.`

**P31 `R5`**

- Set 61.75 (f): `may use only one foreign pilot license as a basis`, `must be written in English or accompanied by an English transcription that has been signed by an official or representative of the foreign aviation authority`

**P32 `A2`**

- Label: `VFR: commercial, 500 h; instrument rating in many cases`
- Summary: `Outside those cases, under VFR: at least a commercial certificate and 500 hours, including 100 cross-country and 25 at night (whether the night hours must be cross-country is unsettled). Airplanes also need an instrument rating or an ATP; so do helicopters for VFR over-the-top and for air ambulance operations.`
- Set 135.243 (b)(1): `commercial pilot certificate with appropriate category and class ratings`, `appropriate type rating for that aircraft, if required`
- Add 135.603 (section text): `a pilot in command of a helicopter air ambulance operation`, `holds a helicopter instrument rating or an airline transport pilot certificate`

**P32 `A3`**

- Set 135.243 (c)(1): `commercial pilot certificate with appropriate category and class ratings`, `if required, an appropriate type rating`

**P33 `R2`**

- Summary: `FAA medical, or U.S. driver's license unless your last FAA application was denied, last medical or special issuance suspended, revoked or withdrawn, or you know of a disqualifying condition.`
- Set 61.23 (c)(2)(ii): `Have been found eligible for the issuance of at least a third-class airman medical certificate`
- Set 61.23 (c)(2)(iii): `suspended or revoked or most recent Authorization for a Special Issuance of a Medical Certificate withdrawn`

**P33 `R3`**

- Add 61.309 (section text): `receive and log ground training from an authorized instructor or complete a home-study course`
- Add 61.39 (a)(1)(i): `Within the 24-calendar-month period`

**P33 `R4`**

- Add or replace, so that one citation of this paragraph reads 61.313 (a): `2 hours of cross-country flight training` (occurrence 1), `10 takeoffs and landings to a full stop` (occurrence 1), `at least 25 nautical miles between the takeoff and landing locations` (occurrence 1)
- Add or replace, so that one citation of this paragraph reads 61.313 (a): `2 hours of flight training with an authorized instructor` (occurrence 1), `in preparation for the practical test within the preceding 2 calendar months` (occurrence 1)

**P33 `M1`**

- Summary: `Sport pilot certificate at 17, after 20 hours (15 with an instructor, 5 solo) and both tests.`

**P33 `L1`**

- Summary: `Airplane limits include a VS1 of at most 59 knots CAS at maximum takeoff weight and at most 4 seats; retractable gear or a manual controllable-pitch propeller needs training and an endorsement.`

**P33 `L3`**

- Summary: `Limits include no night without the endorsement, no Class A, nothing above 10,000 feet MSL or 2,000 feet AGL (whichever is higher), 3 statute miles visibility.`

**P33 `L4`**

- Label: `VH above 87 kt, or 87 and below: training and endorsement`
- Add 61.327 (a)(1): `Receive and log ground and flight training from an authorized instructor`
- Add 61.327 (a)(2): `Receive a logbook endorsement from the authorized instructor who provided the training`
- Add 61.327 (b)(1): `Receive and log ground and flight training from an authorized instructor`
- Add 61.327 (b)(2): `Receive a logbook endorsement from the authorized instructor who provided the training`
- Add 61.327 (c): `logged flight time as pilot in command of an airplane`, `prior to April 2, 2010`

**P33 `E1`**

- Label: `Training and endorsement: Class B, C, D, towered airports`

**P33 `C2`**

- Label: `Ground training and tests: sport; instructing unless exempt`
- Add 61.407 (b): `must receive and log ground training from an authorized instructor`
- Add 61.405 (a): `you must receive a logbook endorsement certifying you are prepared for the test`
- Add 61.407 (a): `must receive and log ground training from an authorized instructor on the fundamentals of instruction`
- Add 61.39 (a)(1)(i): `Within the 24-calendar-month period`

**P33 `C4`**

- Label: `Airplane: 150 h; 100 PIC, 15 in sport airplanes; 25 XC`
- Add or replace, so that one citation of this paragraph reads 61.411 (section text): `25 hours of cross-country time` (occurrence 1), `10 hours of cross-country time in a single-engine airplane`, `15 hours of flight time as pilot in command in a single-engine airplane that is an aircraft meeting the performance limits and design requirements`

**P33 `M2`**

- Label: `Sport flight instructor: sport training only`
- Summary: `At 18, after 150 hours (airplane) and tests. In airplanes, teach only for sport pilot and sport instructor certificates and privileges; pay is allowed.`
- Set 61.413 (a): `within the limits of your certificate and rating`, `to issue endorsements related to`
- Add 61.413 (a)(1): `A student pilot seeking a sport pilot certificate`
- Add 61.413 (a)(3): `A flight instructor certificate with a sport pilot rating`
- Add 61.413 (a)(5): `Sport pilot privileges;`

**P33 `K1`**

- Summary: `Teach only in sport aircraft, at most 8 flight-training hours in 24 consecutive hours, carrying one person at most.`

**P33 `K2`**

- Label: `Own endorsement to teach: towers, night, speed, gear/prop`
- Add 61.415 (f): `unless you have the endorsement specified in § 61.327 (a)`
- Add 61.415 (g): `unless you have the endorsement specified in § 61.327 (b)`
- Add 61.415 (l): `unless you have received training and an instructor endorsement validating proficiency`

**P33 `M0`** (new note, kind `interpretation`)

- `If you aren't a U.S. citizen, U.S. national or DoD endorsee, TSA rules apply to this training too: a valid TSA Determination of Eligibility, notice to TSA by the training provider, and a waiting period before training starts. You can't train after the eligibility expires (49 CFR 1552.7, 1552.31, 1552.51). TSA decides eligibility, so ask TSA first.`

**P34 `A0`**

- Summary: `This part covers civil small drones (under 55 pounds) in the United States, except aircraft under the federal recreational flying exception, among others.`
- Add 107.3 [Small unmanned aircraft]: `weighing less than 55 pounds`

**P34 `L3`**

- Summary: `Someone without the certificate, or not current under the recency rule, may fly the controls only under the direct supervision of a remote pilot in command who can immediately take control.`
- Add 107.12 (a)(1): `satisfies the requirements of § 107.65`
