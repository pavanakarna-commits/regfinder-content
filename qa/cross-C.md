# Cross-check C: corrected P02, P03, P05, P06, P07, P08, P11, P13, P35

- **QA:** studio QA (qa-engineer agent). I wrote none of this content and did not do audit C.
- **Date:** 2026-12-28. **Content:** `wip/live-corrections-audit` @ `a1619af`, compared with `8136c4e`. **Pack:** 21, opened read-only.
- **Method:** I read the regulation behind every changed card in full, with sibling paragraphs. I judged each card against the rule, not against audit C's proposal. I also read each summary as the app shows it: one paragraph without the card labels.
- No pathway or `check` block was edited. No build or simulator was run.

## First-round decisions (replaced by "Final" at the end)

| Pathway at `a1619af` | Decision | P1 | P2 | P3 |
|---|---|---|---|---|
| P02 v5 CFI limitations | **PASS** | 0 | 0 | X-4 |
| P03 v3 CFI records | **PASS** | 0 | 0 | 0 |
| P05 v3 CFII and MEI | **PASS** | 0 | 0 | 0 |
| P06 v3 Instructor recent experience | **PASS** | 0 | 0 | X-5 |
| P07 v3 Giving a flight review or IPC | **PASS** | 0 | X-2 | X-1 |
| P08 v4 Additional endorsements | **PASS** | 0 | X-3 | 0 |
| P11 v4 Private pilot privileges | **PASS** | 0 | 0 | X-6 |
| P13 v6 PIC currency | **PASS** | 0 | 0 | 0 |
| P35 v3 Logging time | **PASS** | 0 | 0 | X-7, X-8 |

No P0 or P1. Two P2, six P3. All eight P1s and nine P2s from audit C are fixed. A PASS covers this commit only; any edit, including the ones below, needs its changed cards read again.

## Findings

### P2

**X-2. P07 `LP`: the joined summary doesn't say what is needed.** It reads "Needed when acting as PIC or required crew, ...", straight after the simulator sentence. The old text began "A medical certificate is needed". The label, highlights and note are right.

**X-3. P08 `X1`: the joined summary reads as a requirement, not an exemption.** "Not needed with" was removed, leaving "Logged PIC time in that kind of airplane before August 4, 1997, or approved training plus ...". The rule content is right.

### P3

- **X-1, P07 `LD`:** the main 91.109(b) limits are highlighted, including that the pilot flying must serve as PIC and the instructor's 25 hours. Two things are unclear. The 91.109(c)(3) highlight stops at "in a single-engine airplane", so it doesn't read as a limit on throwover wheels. And no note says what the PIC condition means for a lapsed pilot: the `LP` note says the instructor normally acts as PIC on that review, which isn't allowed with a throwover wheel.
- **X-4, P02:** `L4s` and `L7d` give their main condition only in the label, so the joined summary leaves it out. `L2` refers to "the instrument card", which means nothing in a paragraph. `L8g` is shortened to make room.
- **X-5, P06 `X3`:** the highlight stops before "appropriate to the flight instructor rating sought".
- **X-6, P11:** in the joined summary, `P6` and `P7` don't say they are about towing and production tests. The `P6` highlight "Within 24 calendar months before the flight has" stops before what is required. `P2` is shortened to make room.
- **X-7, P35 `G15`:** "Carry it" has nothing to refer to in the joined summary, and "sport instructors when training" could mean receiving training. `G4` is shortened to make room.
- **X-8, P35 `G13`:** the new highlight dropped "straight-line". The summary still has it.

## Exact replacements

"..." separates highlights in the same paragraph. Each highlight line replaces that paragraph's highlights, or adds the paragraph if the card doesn't cite it. Everything not listed stays. X-2, X-4, X-6 and X-7 must each go in whole, because the shorter cards make room for the longer ones.

- **X-1, P07 `LD`**
  - highlight, 91.109 (c)(3): "equipped with fully functioning dual controls" ... "in a single-engine airplane, equipped with a single, functioning, throwover control wheel"
  - note: In an airplane with only a throwover wheel, the pilot being reviewed must be able to act as pilot in command and do so for the whole flight. A pilot whose flight review has lapsed can't, so that review needs an aircraft with fully functioning dual controls.
- **X-2, P07 `LP`**
  - summary: The instructor needs a medical or BasicMed as PIC or required crew, including safety pilot in simulated instrument flight.
- **X-2, P07 `I2`**
  - summary: The applicable ACS areas for the rating held.
- **X-3, P08 `X1`**
  - summary: Exempt: logged PIC time in that kind of airplane before August 4, 1997, or approved training plus a documented operator competency check in that kind.
- **X-4, P02 `L2`**
  - summary: Teach only in a category and class on both certificates, except some instrument training.
- **X-4, P02 `L4s`**
  - summary: Endorse solo only for prepared students you trained; cross-country and Class B add checks.
- **X-4, P02 `L7d`**
  - summary: Flight instruction needs dual controls, with limited throwover-wheel exceptions.
- **X-4, P02 `L8g`**
  - summary: Ground training an initial instructor applicant needs 24 calendar months and 40 hours given, or 100 hours in an approved course.
- **X-5, P06 `X3`**
  - highlight, 61.199 (a)(3)(ii): "U.S. Armed Forces instructor pilot or pilot examiner training course" ... "additional aircraft qualification" ... "flight instructor rating sought"
- **X-6, P11 `P2`**
  - summary: With passengers, pay at least a pro rata share; share only fuel, oil, airport expenditures or rental fees.
- **X-6, P11 `P6`**
  - summary: Tow only with 100 hours PIC in the tow aircraft's category, class and type, tow endorsements and recent towing experience.
  - highlight, 61.69 (a)(6)(i): "Made at least three actual or simulated tows" ... "while accompanied by a qualified pilot"
  - highlight, 61.69 (a)(6)(ii): "Made at least three flights as pilot in command of a glider or unpowered ultralight vehicle towed by an aircraft."
- **X-6, P11 `P7`**
  - summary: Production tests: powered parachute or weight-shift only, 100 hours PIC in that category and class, test familiarity.
- **X-7, P35 `G15`**
  - summary: Carry logbook or endorsement evidence: sport pilots always, sport instructors when teaching. Carry logbook: recreational pilots on certain solo flights, students on solo cross-countries.
- **X-7, P35 `G4`**
  - summary: Commercial or ATP holders rated in the aircraft, performing supervised PIC duties in an approved PIC training program; the supervising PIC certifies it.
- **X-8, P35 `G13`**
  - highlight, 61.1 (b)[Cross-country time](ii)(B): "straight-line distance of more than 50 nautical miles from the original point"

## Audit C findings

| Finding | Status at `a1619af` |
|---|---|
| C-1 P02 dual controls | Fixed by `L7d` |
| C-2 P02 category and class | Fixed: `L2`, `L3` match 61.195(b), (c)(1), (c)(2) |
| C-3 P03 training entry | Fixed by `R4b` |
| C-4 P08 pressurized | Fixed in `C3` |
| C-5 P08 kind of airplane | Fixed in `X1`; wording, X-3 |
| C-6 P11 BasicMed exclusions | Fixed in `P8` and its note |
| C-7 P13 passed | Fixed in `N3` |
| C-8 P35 who carries a logbook | Fixed in `G15`; wording, X-7 |
| C-9 P02 solo endorsements | Fixed by `L4s`; wording, X-4 |
| C-10 P05 `A3` | Fixed |
| C-11 P07 type rating | Fixed in `LB` |
| C-12 P07 safety pilot | Fixed in `LP`; wording, X-2 |
| C-13 P07 dual controls | Fixed by `LD`; highlight and note, X-1 |
| C-14 P11 event flights | Fixed in `P3` |
| C-15 P11 towing | Fixed in `P6`; highlight, X-6 |
| C-16 P35 `G4` | Fixed |
| C-17 P35 `G8` | Fixed |
| C-18 to C-21, C-23 to C-25 | Fixed |
| C-22 P06 `X3` | Fixed; highlight, X-5 |
| C-26 P13 `N4`, `N5`; P35 `G13` | Fixed; `G13` highlight, X-8 |

## Changed cards

| Card | Rule read | Result |
|---|---|---|
| P02 `L2` | 61.195(b) | Correct. X-4 |
| P02 `L3` | 61.195(b), (c) | Correct, including no waiver in multiengine airplanes |
| P02 `L4s` (new) | 61.195(d)(1)-(3) | Correct. X-4 |
| P02 `L7` | 61.195(g)(2) | Correct |
| P02 `L7d` (new) | 91.109(a), (b); 61.195(g)(1) | Correct. The balloon exception is left out, which is the strict side. X-4 |
| P02 `L8` | 61.195(h)(2) | Correct: trained and endorsed, last 24 months, 80% first time |
| P03 `R2`, `R4`, `R4b` (new) | 61.189; 61.51(h)(2) | Correct |
| P05 `A3`, `A6`, `B6`, `L1` | 61.185(a); 61.187; 61.195(c) | Correct |
| P06 `D2`, `O7`, both notes | 61.19(d); 61.197; AC 61-65K 30.4 | Correct; the words cut carried no condition |
| P06 `X3` | 61.199(a)(3) | Correct. X-5 |
| P07 `LB` | 61.195(b), (e) | Correct |
| P07 `LP` | 61.23; 91.109(c)(1) | Correct; agrees with P12 `D4`. X-2 |
| P07 `LD` (new) | 91.109(a)-(c) | Correct. X-1 |
| P07 `I3`, `R0` note | 61.57(d); 61.56(d) | Correct |
| P08 `A2`, `B1`, `C1`, `C3` | 61.31(e)-(g) | Correct |
| P08 `X1` | 61.31(e)(2), (f)(2) | Correct. X-3 |
| P11 `P3` | 91.146 | Correct |
| P11 `P5`, `P7` | 61.113(f), (h) | Correct. `P7` wording, X-6 |
| P11 `P6` | 61.113(g); 61.69 | Correct. X-6 |
| P11 `P8` and note | 61.113(i); 61.23(c)(3); 68.9 | Correct |
| P13 `N3`, `N4`, `N5` | 61.56(d), (e), (g) | Correct |
| P35 `G0`, `G9` | 61.51(a), (g) | Correct without a summary |
| P35 `G3` and note | 61.51(e)(1)(i)-(iii) | Correct |
| P35 `G4` | 61.51(e)(1)(iv) | Correct |
| P35 `G8` and note | 61.51(f); 135.99(c) | Correct |
| P35 `G11`, `G14` | 61.51(g)(4), (5), (j) | Correct |
| P35 `G13` | 61.1(b) cross-country time | Correct. X-8 |
| P35 `G15` | 61.51(i) | Correct. X-7 |

## Questions asked

- **P35 `G3`, changed without a finding:** the change is right. 61.51(e)(1)(iii) excludes sport and recreational pilots from logging PIC in the more-than-one-pilot case only; they can still log as sole manipulator or sole occupant.
- **P35 `G15`, sport-rated instructors:** right to add. 61.51(i)(5) makes them carry a logbook or other evidence of endorsements on all flights when providing flight training.
- **P35 `G0` and `G9` summaries removed:** the labels and highlights keep every condition. The joined summary no longer mentions what must be logged or instrument time.
- **P35 `G11`, `G14` and P11 `P5`, `P7` shortened:** no condition lost.
- **BasicMed, P11 `P8` against the P12 fixes in audit D:** they agree on the limits, the July 14, 2006 date, the bars, the special-issuance conditions, physician's care, and the 24- and 48-month periods.
- **P07 `LD`, 91.109(c)(3):** the author was right to include it; see X-1.

## Mechanics

| Check | Result |
|---|---|
| Compiler, `a1619af`, 35 pathways | 0 errors, 1,708 highlights |
| Highlights in these nine (317), own script | All exact and in the cited paragraph |
| Longest joined summary | 200 words (P06, P07, P35), at the limit |
| Compiler, every replacement above applied to a scratch copy | 0 errors, 1,714 highlights, longest summary in the edited six 200 words |
| 21 cited CFR sections, and 68.9, pack against the live eCFR of 12/22/2026 | Same text |

## Not verified

- Appendices F and G to Part 141, which unchanged cards cite, were not compared with the eCFR.
- I read all of P02, P07, P11 and P35 at this commit. In the other five I read the changed cards in depth and relied on audit C for the unchanged ones.
- How the cards look in the app.
- **Due 2027-03-01:** an amendment to 61.51 (89 FR 80050) changes the certificate-date item in a training entry. Read P03 `R4b` and P35 `G12` again then.

## Second round: `50fa317` (replaced by "Final" below)

- **Content:** `wip/live-corrections-audit` @ `50fa317`, compared line by line with `a1619af` and with the replacements above. This round replaced the first-round decisions.
- **Standard:** PASS means I would publish the chart as it stands. That is stricter than the "P0 or P1 only" rule used above.

| Pathway at `50fa317` | Decision | Open |
|---|---|---|
| P02 v6 CFI limitations | **PASS** | none |
| P03 v3 CFI records | **PASS** | none; file identical to `a1619af` |
| P05 v3 CFII and MEI | **PASS** | none; file identical to `a1619af` |
| P06 v4 Instructor recent experience | **PASS** | none |
| P07 v4 Giving a flight review or IPC | **FAIL** | Y-1 (P2) |
| P08 v5 Additional endorsements | **PASS** | Y-2 (P3) |
| P11 v5 Private pilot privileges | **PASS** | Y-3 (P3) |
| P13 v6 PIC currency | **PASS** | none; file identical to `a1619af` |
| P35 v4 Logging time | **PASS** | none |

### Changes checked

- X-1 to X-8 are applied word for word. The only card difference from this report is the P35 `G4` highlight. The other edits are version numbers, the `liveCorrections` line and the authoring notes.
- **P35 `G4` is safe.** The three highlights show that the supervising PIC logs the training, certifies it and attests with a signature, which is what 61.51(e)(1)(iv)(D) requires. "Certifies it" in the summary is true, and the card shows the logging step.
- None of the six changed charts has start points or training-basis views, and no other chart embeds them, so each has one joined summary. I read each in the app's own sentence order (requirements, then limits; `AnswerLayout` on `wip/m2c`). The review above used file order.
- Compiler, 35 pathways at `50fa317`: 0 errors. All 325 highlights in the nine are exact.

### Findings

**Y-1 (P2, blocks P07). `LP` says every instructor needs a medical, which is wrong for gliders and balloons.** It reads "The instructor needs a medical or BasicMed as PIC or required crew, ...". 61.23(b)(6)(ii) requires none for a flight instructor with a glider rating, and 61.23(b)(5) and (b)(6)(i) require none for balloon training. This chart covers gliders (`F2`, `I3`), and P12 `D2` already makes the glider exception. The wording was my own X-2 replacement. The published text had the same gap but was less absolute. It is stricter than the rule, so not a P1.

- **P07 `LP`**
  - summary: Except in gliders and balloons, instructors as PIC, required crew or safety pilot need a medical or BasicMed.
  - add highlight, 61.23 (b)(5): "in a balloon if the person is providing flight training"
  - add highlight, 61.23 (b)(6)(ii): "A glider category rating"
  - add to the end of the note: No medical is needed to instruct in a glider or balloon. An instructor with a sport pilot rating may be able to use a U.S. driver's license instead; see 61.23(c).

**Y-2 (P3). P08 `D2`:** the same fault as X-3, which I missed. In the joined summary, "Tailwheel PIC time logged before April 15, 1991." doesn't say it is an exemption. The published text is the same.

- **P08 `D2`** summary: Exempt: tailwheel PIC logged before April 15, 1991.

**Y-3 (P3). P11 `P5`:** the joined summary doesn't say that this applies only to aircraft salesmen. The published text has the same gap; the label and highlight are right.

- **P11 `P5`** summary: Aircraft salesmen with 200+ hours logged: demonstrate aircraft to prospective buyers.

All three together compile with 0 errors on a scratch copy (P07 199 words, P08 200, P11 200). Y-2 and Y-3 are optional. If they are applied, P08 and P11 need a diff check at the new commit.

Several joined sentences in P07, P08 and P35 still depend on their card labels for the subject, such as P35 `G5` and `G7`. They are unclear alone but not wrong, and most were already published that way.

## Final

- **Content:** `wip/live-corrections-audit` @ `3d1888a`, compared line by line with `50fa317`.
- **Standard:** PASS means I would publish the chart as it stands.

| Pathway at `3d1888a` | Decision | Open |
|---|---|---|
| P02 v6 CFI limitations | **PASS** | none |
| P03 v3 CFI records | **PASS** | none |
| P05 v3 CFII and MEI | **PASS** | none |
| P06 v4 Instructor recent experience | **PASS** | none |
| P07 v5 Giving a flight review or IPC | **PASS** | Z-1 (P3, optional) |
| P08 v6 Additional endorsements | **PASS** | none |
| P11 v6 Private pilot privileges | **PASS** | none |
| P13 v6 PIC currency | **PASS** | none |
| P35 v4 Logging time | **PASS** | none |

### Changes checked

- P02, P03, P05, P06, P13 and P35 are identical to `50fa317`, authoring notes included.
- Y-1, Y-2 and Y-3 are applied word for word, including `LP`'s highlights and first two added sentences. The only text I hadn't written is the night sentence below. The other edits are version numbers, the `liveCorrections` line and the authoring notes.
- I read the joined summaries of P07, P08 and P11 again in the app's sentence order. No new problem.
- Compiler, 35 pathways: 0 errors. All 327 highlights in the nine are exact. 61.3, 61.23, 61.315, 61.329 and 61.415 match the live eCFR of 12/22/2026.

### The night sentence in P07 `LP`

"At night, however, an instructor flying with sport pilot privileges needs a medical certificate or BasicMed in any aircraft, including a glider or balloon." **Correct.**

- **61.329(b)** is the direct source. To act as PIC at night with a sport pilot certificate, a pilot must hold a medical or meet 61.113(i), which is BasicMed. It has no glider or balloon exception.
- **61.23(c)(1)(vi)** says the same "notwithstanding" (b)(1), (b)(2) and (b)(6). So neither (b)(2) nor (b)(6)(i) exempts anyone who is using sport pilot privileges at night. A driver's license alone isn't enough either, because the flight must meet 61.113(i).
- **61.415(n)** doesn't itself require a medical. It requires a sport-rated instructor to have the night experience and endorsement in 61.329 before teaching at night. It supports the topic, not the medical point.
- **Who is still exempt at night:** (c)(1)(vi) doesn't override (b)(3), (b)(4), (b)(5) or (b)(7). A pilot using a glider rating in a glider, a private pilot with a balloon rating, a commercial balloon pilot giving training, and an instructor who is neither PIC nor required crew still need no medical.
- **"Flying with sport pilot privileges" catches the right group.** It turns on the privileges used, not on the instructor's rating. It includes a private pilot flying on sport privileges, and leaves out a sport-rated instructor who flies a glider on a glider rating.

**Z-1 (P3, optional).** "Flying with" could be read to include an instructor who is aboard but isn't PIC or required crew, whom 61.23(b)(7) still exempts. That reading is on the strict side, and the card highlights (b)(7). A closer match to 61.329:

- **P07 `LP`** note, last sentence: At night, however, an instructor acting as pilot in command with sport pilot privileges needs a medical certificate or BasicMed in any aircraft, including a glider or balloon.

This compiles with 0 errors. P12 `D4` has the same sentence, so change both or neither. P12 is not part of this sign-off. If Z-1 is applied, P07 needs a diff check at the new commit.
