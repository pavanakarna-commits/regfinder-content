# Audit C: live charts P02, P03, P05, P06, P07, P08, P11, P13 and P35

- **QA:** qa-engineer agent. I wrote none of this content.
- **Date:** 2026-12-28. **Content:** `main` `8d86354`. The labels and summaries in pack 21 are identical to these files, so every finding here is live.
- **Pack:** 21, opened read-only. **Guidance used:** FAA AC 61-65K and AC 61-98E, downloaded today.
- **Severity:** P1 = could lead someone to break a rule, or to believe they qualify when they don't. P2 = incomplete in a way that matters. P3 = wording, or a condition the card's own highlight or summary already shows. P1 blocks sign-off.

## Result

| Pathway | Decision | P1 | P2 | Reason |
|---|---|---|---|---|
| P02 v4 CFI limitations | **FAIL** | C-1, C-2 | C-9 | Dual controls missing; instrument training in a twin reads as CFII only |
| P03 v2 CFI records | **FAIL** | C-3 | none | Leaves a required item out of a training entry |
| P05 v2 CFII and MEI | **PASS** | none | C-10 | |
| P06 v2 Instructor recent experience | **PASS** | none | none | |
| P07 v2 Giving a flight review or IPC | **PASS** | none | C-11, C-12, C-13 | |
| P08 v3 Additional endorsements | **FAIL** | C-4, C-5 | none | Two exemption cards drop the kind of aircraft |
| P11 v3 Private pilot privileges | **FAIL** | C-6 | C-14, C-15 | BasicMed card omits who can't use it |
| P13 v5 PIC currency | **FAIL** | C-7 | none | Doesn't say the checkride must be passed |
| P35 v2 Logging time | **FAIL** | C-8 | C-16, C-17 | Sport pilots told only students carry a logbook |

Totals: 8 P1, 9 P2, 9 P3. A PASS covers this exact version. I left the `check` blocks alone; those on the six FAIL pathways should not be relied on.

## P1

**C-1. P02 L7: dual controls are missing.** 61.195(g)(1) requires all training to be given in an aircraft that complies with 91.109, and 91.109(a) requires "fully functioning dual controls". L7 cites only (g)(2), two pilot stations, and limits that to certificate or rating training. The chart's own routing question is "airplane with only one set of flight controls, can I still instruct in it". An airplane with two seats and one throwover wheel passes the card as written. Fix: new card L7d, and a clearer L7 label.

**C-2. P02 L2 and L3: the category and class rule is waived too widely.** L2 excepts "the instrument cases below". L3 then says only that a CFII is needed and "multiengine airplanes add rules". Together they read as if a CFII without a multiengine instructor rating may give this instrument training in a twin. 61.195(c)(2) requires the paragraph (b) ratings there. In other aircraft, 61.195(c)(1)(ii) waives them only if the instructor holds a commercial or ATP certificate rated for the aircraft and the trainee is rated in it. P05 LM has the twin rule right.

**C-3. P03 R4: a training entry's required contents are incomplete.** 61.51(h)(2)(ii) also requires the "certificate expiration date or recent experience end date". The summary reads as the full list and stops at the certificate number. "Do I need to put my CFI certificate number and expiration next to my signature" is a routing question here. The notes show the date was left out on purpose, to avoid a coming amendment, but it is required now. P35 G12 has it. **From March 1, 2027** the rule asks only for the "recent experience end date" (89 FR 80050, instruction 10), so P03 and P35 G12 must change then.

**C-4. P08 C3: the high-altitude exemption drops "in a pressurized aircraft".** 61.31(g)(3) exempts a listed check only if it was done "in a pressurized aircraft", or a simulator or device representing one. The card says "a U.S. military PIC check, or an operator PIC check". A military helicopter pilot, or a charter pilot checked in an unpressurized airplane, would believe they are exempt.

**C-5. P08 X1: the complex and high-performance exemptions drop the kind of airplane.** 61.31(e)(2) and (f)(2) are separate. The competency check must be "in a complex airplane" for one and "in a high performance airplane" for the other. The card merges them and says "an operator competency check". A charter pilot checked in a fixed-gear, high-performance single would believe they are exempt from the complex endorsement. "Logged" is also missing for the time before August 4, 1997.

**C-6. P11 P8: the BasicMed card omits who can't use it.** The highlight stops at the driver's license, just before "meets the requirements of § 61.23(c)(3)". The note mentions a prior medical, course and exam, but not that a suspended or revoked medical, a withdrawn special issuance or a denied application rules a person out (61.23(c)(3)(ii) to (iv)). Review A rated the same gap P1 in P10 (P10-3).

**C-7. P13 N3: "passed" is missing.** 61.56(d) relieves a person who has "passed any of the following". The card says "a checkride ... counts" and "an examiner's practical test ... replaces it". "Passed" is not in the label, summary or highlight, so a pilot who failed a checkride could believe the flight review is reset.

**C-8. P35 G15: only students are named as having to carry a logbook.** 61.51(i)(3) requires a sport pilot to carry the logbook, or other evidence of endorsements, "on all flights". 61.51(i)(4) requires recreational pilots to carry it on certain solo flights. "Do I have to carry my logbook" is a routing question here. No card in the 35 pathways cites (i)(3).

## P2

**C-9. P02: the limits on solo endorsements are missing.** 61.195(d)(1) to (3) bar endorsing a student for solo unless the instructor gave the training and made the required findings. L4 is titled "Endorsement limits" but lists only the flight review and IPC. The L0 note lists what isn't shown and doesn't mention these.

**C-10. P05 A3: "ground training" drops "logged" and "from an authorized instructor"** (61.185(a)). This rule has no home-study option. Review A rated the same gap P2 in P04 (P04-3).

**C-11. P07 LB: the type rating is missing.** 61.195(b)(3) and (e) bar instruction in an aircraft that needs a type rating unless the instructor holds it. The card names only category and class.

**C-12. P07 LP: it doesn't say that hood work makes the instructor required crew.** 91.109(c)(1) requires a safety pilot in simulated instrument flight. That is the normal way to give an IPC in visual conditions, so an instructor without a medical or BasicMed usually can't give one in an aircraft. P19's note on I6 already says a safety pilot needs a medical or BasicMed. "Required crew" is in the summary, which is why this isn't P1.

**C-13. P07: nothing on dual controls.** 91.109(a) applies to flight reviews and IPCs. 91.109(b) allows a throwover wheel only under conditions, including 25 hours PIC in the make and model for the instructor. "Can I give a flight review in the customer's own airplane" is a routing question.

**C-14. P11 P3: "when the sponsor and pilot meet that rule" doesn't say what the rule is.** The only condition named is 500 hours. 91.146 also requires day VFR, a flight within 25 statute miles that begins and ends at one airport, yearly event limits, limited reimbursement and at least seven days' notice to the FAA.

**C-15. P11 P6: "if you meet the towing requirements" names none of them,** and the highlight leaves out § 61.69. "Can a private pilot tow gliders" is a routing question. 61.69 requires 100 hours PIC, endorsements and recent experience.

**C-16. P35 G4: two conditions on supervised PIC time are missing.** The pilot must hold the aircraft rating (61.51(e)(1)(iv)(A)), and the supervising PIC must log, certify and sign (D).

**C-17. P35 G8: "only where more than one pilot is required" is too strict.** 61.51(f)(3) and (4) also allow it in an approved second-in-command program (135.99(c)) and in some government operations. "Can I log SIC in a single pilot airplane" is a routing question. The error is on the strict side. A note is enough.

## P3

- **C-18, P02 L8:** "trained" and "on their first attempt" are not highlighted, and the summary says only "endorsed".
- **C-19, P03 R2:** the record must also name each person.
- **C-20, P05 L1:** the label reads as if a CFII may give all type, commercial and ATP training. The summary says "instrument training".
- **C-21, P05 A6 and B6:** the simulator option has no highlight.
- **C-22, P06 X3:** the military course also needs an added aircraft qualification. "Qualifying" hints at it.
- **C-23, P06 notes on D1 and D2:** they say the rule is unclear about renewing older certificates. AC 61-65K ¶30.4 answers it: the renewed certificate has no expiration date. By my arithmetic, any older certificate not renewed that way expired by the end of November 2026.
- **C-24, P07 I3 and the R0 note:** "training device" should be "flight training device", and "checkrides" should be "a passed checkride".
- **C-25, P08 B1:** "the same training" could read as one course covering both endorsements. B1, A2 and C1 are also shortened to make room for C-4 and C-5.
- **C-26, P13 N4 and N5, P35 G13:** the period for a proficiency program phase, "undergoing training", and "original point of departure" are not highlighted.

## Replacement text

New highlights are exact pack text. "Set" replaces that paragraph's highlights, or adds the citation if the card doesn't have it. Everything not listed stays. All of it was applied together to a scratch copy: **0 compiler errors in all 35 pathways**, no label over 60 characters. My own checker found every highlight in the active section, exact and unique, apart from one existing P08 A2 highlight that occurs twice and has an `occurrence` number.

Summary words (cap 200): P02 199, P03 118, P05 161 and 196 (Part 61 and 141), P06 200, P07 200, P08 199, P11 200, P13 157, P35 200.


### P02

**`L0`** (C-9)

- Note: `Specialised limits (Category II and III, night vision goggles, simplified flight controls, recreational pilot endorsements) are not shown here.`

**`L2`** (C-2)

- Summary: `Teach only in a category and class on both certificates, except as the instrument card allows.`

**`L3`** (C-2)

- Summary: `Instrument training for an instrument rating, a type rating not limited to VFR, or the commercial or ATP certificate needs a CFII who also meets the category and class rule or, except in multiengine airplanes, holds a commercial or ATP certificate rated for the aircraft and trains a pilot rated in it.`
- Set 61.195 (c)(2): `If the flight instructor is conducting the instrument training in a multiengine airplane` + `and meet the requirements of paragraph (b) of this section`
- Set 61.195 (c)(1)(i): `Meet the requirements of paragraph (b) of this section`
- Set 61.195 (c)(1)(ii): `with the appropriate category and class ratings for the aircraft` + `provided the pilot receiving instrument training holds a pilot certificate with category and class ratings appropriate`

**`L4s`** (C-9): new `limit` card after `L4`

- Label: `Endorsing solo: you gave the training, student is prepared`
- Summary: `Cross-country and Class B solo add their own checks.`
- Set 61.195 (d)(1)(i): `Given that student the flight training required for solo flight privileges`
- Set 61.195 (d)(1)(ii): `Determined that the student is prepared to conduct the flight safely`
- Set 61.195 (d)(2): `has determined the student's flight preparation, planning, equipment, and proposed procedures are adequate`
- Set 61.195 (d)(3)(i): `Given that student ground and flight training in that Class B airspace or at that airport`
- Set 61.195 (d)(3)(ii): `Determined that the student is proficient to operate the aircraft safely.`
- Edges: add `["L0", "L4s"]`

**`L7`** (C-1)

- Label: `Certificate or rating training: two pilot stations`

**`L7d`** (C-1): new `limit` card after `L7`

- Label: `Flight instruction: fully functioning dual controls`
- Summary: `A single throwover control wheel is allowed only in limited cases.`
- Set 91.109 (a): `unless that aircraft has fully functioning dual controls` + `instrument flight instruction may be given in an airplane that is equipped with a single, functioning throwover control wheel`
- Set 91.109 (b): `to conduct a flight review required by § 61.56 of this chapter, or to obtain recent flight experience or an instrument proficiency check`
- Set 61.195 (g)(1): `in an aircraft that complies with the requirements of § 91.109`
- Edges: add `["L0", "L7d"]`

**`L8`** (C-18)

- Summary: `Flight training an initial applicant needs 24 calendar months and 200 hours given; or 5 applicants for a pilot certificate or rating trained and endorsed in 24 calendar months, 80% passing first time; or the 200 hours plus an approved enhanced qualification program.`
- Set 61.195 (h)(2)(ii): `Have trained and endorsed, during the preceding 24 calendar months, at least five applicants` + `at least 80 percent` + `passed that test on their first attempt`


### P03

**`R2`** (C-19)

- Summary: `Keep a record of who you endorsed for solo and when, and of who you endorsed for a test, with kind, date and result.`
- Set 61.189 (b)(1): `The name of each person whose logbook that instructor has endorsed for solo flight privileges, and the date of the endorsement`
- Set 61.189 (b)(2): `The name of each person` + `the kind of test, the date, and the results`

**`R4`** (C-3)

- Summary: `Each training entry is endorsed legibly and includes a description of the training and the lesson length.`
- Set 61.51 (h)(2)(ii): `a description of the training given, the length of the training lesson`

**`R4b`** (C-3): new `requirement` card after `R4`

- Label: `Your signature, number, and expiration or end date`
- Summary: `Each training entry also needs the instructor's signature, certificate number, and certificate expiration date or recent experience end date.`
- Set 61.51 (h)(2)(ii): `the authorized instructor's signature, certificate number, and certificate expiration date or recent experience end date`
- Edges: add `["R4", "R4b"]`


### P05

**`A3`** (C-10)

- Summary: `Logged ground training from an authorized instructor, and a test on instrument rating knowledge, passed within 24 calendar months before the practical test month.`
- Set 61.185 (a): `must receive and log ground training from an authorized instructor`

**`A6`** (C-21)

- Set 61.183 (h)(2): `Flight simulator or approved flight training device` + `in accordance with a course at a training center`

**`L1`** (C-20)

- Label: `Now: instrument training for IR, type, commercial and ATP`

**`B6`** (C-21)

- Set 61.183 (h)(2): `Flight simulator or approved flight training device` + `in accordance with a course at a training center`


### P06

**`D1`** (C-23)

- Note: `Certificates issued now have no expiration date, but you may instruct only while you meet the 24-month recent experience rule; see the next steps.`

**`D2`** (C-23)

- Note: `FAA guidance (AC 61-65K, 30.4) says an unexpired older certificate renewed before its expiration month is replaced by one without an expiration date. Every older certificate that was not renewed that way has passed its 24 months by the end of November 2026, so its holder needs reinstatement unless overseas-service relief applies.`

**`X3`** (C-22)

- Summary: `Military instructors and examiners: a qualifying check, or course plus added aircraft qualification, within 6 calendar months of applying.`
- Set 61.199 (a)(3)(ii): `Completed a U.S. Armed Forces instructor pilot or pilot examiner training course and received an additional aircraft qualification`


### P07

**`R0`** (C-24)

- Note: `A passed checkride and some passed proficiency checks replace the flight review; see the PIC currency pathway.`

**`LB`** (C-11)

- Label: `Instructor rated: category, class, and type if required`
- Set 61.195 (e): `unless the flight instructor holds a type rating for that aircraft`

**`LP`** (C-12)

- Label: `Instructor as PIC or required crew: medical or BasicMed`
- Summary: `Needed when acting as PIC or required crew, including safety pilot in simulated instrument flight.`
- Set 91.109 (c): `No person may operate a civil aircraft in simulated instrument flight unless`
- Set 91.109 (c)(1): `The other control seat is occupied by a safety pilot`
- Note: `Under simulated instrument flight the instructor is normally the required safety pilot, so needs a medical certificate or BasicMed even when the other pilot is pilot in command. A pilot whose flight review has lapsed may not act as pilot in command, so on that review the instructor normally does.`

**`LD`** (C-13): new `limit` card after `LP`

- Label: `Dual controls, or a throwover wheel under set conditions`
- No summary
- Set 91.109 (a): `unless that aircraft has fully functioning dual controls`
- Set 91.109 (b): `equipped with a single, functioning throwover control wheel` + `to conduct a flight review required by § 61.56`
- Set 91.109 (b)(2): `is qualified to serve and serves as pilot in command during the entire flight`
- Set 91.109 (b)(3): `has logged at least 25 hours of pilot-in-command flight time in the make and model of airplane`
- Edges: add `["F0", "LD"]`, `["I1", "LD"]`

**`I3`** (C-24)

- Summary: `In an aircraft of the category (gliders: also a single-engine airplane) or, except for gliders, a representative simulator or flight training device.`


### P08

**`A2`** (C-25)

- Summary: `Retractable gear, flaps and a controllable-pitch propeller (FADEC-controlled included); retractable gear not needed on seaplanes.`

**`B1`** (C-25)

- Summary: `An engine of more than 200 horsepower (per engine, not combined): similar training in one, and its own endorsement.`

**`X1`** (C-5)

- Label: `Exempt from complex or high-performance: each separately`
- Summary: `Logged PIC time in that kind of airplane before August 4, 1997, or approved training plus a documented operator competency check in that kind.`
- Set 61.31 (e)(2)(i): `has logged flight time as pilot in command of a complex airplane` + `prior to August 4, 1997`
- Set 61.31 (f)(2)(i): `has logged flight time as pilot in command of a high-performance airplane` + `prior to August 4, 1997`
- Set 61.31 (e)(2)(ii): `has received ground and flight training under an approved training program` + `a competency check under § 135.293 of this chapter in a complex airplane`
- Set 61.31 (f)(2)(ii): `has received ground and flight training under an approved training program` + `a competency check under § 135.293 of this chapter in a high performance airplane`

**`C1`** (C-25)

- Summary: `Service ceiling or maximum operating altitude (the lower) above 25,000 feet MSL: logged high-altitude ground training and an endorsement.`

**`C3`** (C-4)

- Summary: `Not needed if documented in a pressurized aircraft or its simulator: PIC time or a pilot check before April 15, 1991, or a U.S. military or operator PIC check.`
- Set 61.31 (g)(3): `can document satisfactory accomplishment of any of the following in a pressurized aircraft, or in a full flight simulator or flight training device`
- Set 61.31 (g)(3)(ii): `Completing a pilot proficiency check for a pilot certificate or rating before April 15, 1991`


### P11

**`P3`** (C-14)

- Label: `Charity, nonprofit, community event flights: conditions`
- Summary: `Only if every event-flight condition is met, including day VFR, within 25 statute miles, yearly event limits, FAA notice 7+ days before, and 500 hours for a private pilot.`
- Set 91.146 (b)(1): `begins and ends at the same airport and is conducted within a 25-statute mile radius`
- Set 91.146 (b)(6): `Each flight is made during day VFR conditions`
- Set 91.146 (b)(7): `Reimbursement of the operator of the aircraft is limited to`
- Set 91.146 (c)(2): `limited to one community event per year`
- Set 91.146 (d): `no more than 4 events per calendar year`
- Set 91.146 (e): `At least seven days before the event`

**`P6`** (C-15)

- Summary: `Only with 100 hours PIC in the tow aircraft's category, class and type, tow endorsements and recent tows.`
- Set 61.113 (g): `who meets the requirements of § 61.69` + `towing a glider or unpowered ultralight vehicle`
- Set 61.69 (a)(2): `at least 100 hours of pilot-in-command time in the aircraft category, class and type, if required`
- Set 61.69 (a)(3): `Has a logbook endorsement from an authorized instructor`
- Set 61.69 (a)(5): `has received a logbook endorsement from the pilot`
- Set 61.69 (a)(6): `Within 24 calendar months before the flight has`

**`P7`** (room for C-14)

- Summary: `Powered parachute or weight-shift only, 100 hours PIC in that category and class, production-test familiarity.`

**`P8`** (C-6)

- Label: `Without a medical: only if every BasicMed condition is met`
- Summary: `BasicMed: a valid U.S. driver's license, an FAA medical held after July 14, 2006, a course and physician exam; no last medical suspended or revoked, special issuance withdrawn, or application denied. Up to 7 occupants, 12,500 pounds and 6 passengers; not above 18,000 feet MSL or 250 knots; U.S. unless authorized.`
- Set 61.113 (i): `provided the pilot holds a valid U.S. driver's license, meets the requirements of § 61.23(c)(3), and complies with this section and all of the following conditions`
- Set 61.23 (c)(3)(i)(B): `At any point after July 14, 2006, have held a medical certificate`
- Set 61.23 (c)(3)(i)(C): `Complete the medical education course`
- Set 61.23 (c)(3)(i)(D): `Receive a comprehensive medical examination from a State-licensed physician`
- Set 61.23 (c)(3)(ii)(C): `Cannot have been suspended or revoked.`
- Set 61.23 (c)(3)(iii): `Special Issuance of a Medical Certificate cannot have been withdrawn`
- Set 61.23 (c)(3)(iv): `cannot have been completed and denied`


### P13

**`N3`** (C-7)

- Label: `A passed checkride or examiner's check counts`
- Summary: `A practical test passed with an examiner, or a proficiency check passed with an examiner, approved check airman or U.S. Armed Force, in that period replaces it.`
- Set 61.56 (d): `passed any of the following need not accomplish the flight review`

**`N4`** (C-26)

- Summary: `So does an FAA-sponsored proficiency program phase satisfactorily completed in that period.`
- Set 61.56 (e): `within the period specified in paragraph (c) of this section` + `one or more phases of an FAA-sponsored pilot proficiency program`

**`N5`** (C-26)

- Summary: `A student pilot in training with a current solo endorsement needs none.`
- Set 61.56 (g): `is undergoing training for a certificate and has a current solo flight endorsement`


### P35

**`G0`** (room for C-8)

- Summary: remove it; the highlights already say it

**`G3`** (room for C-8)

- Summary: `As sole manipulator if rated, as sole occupant, or as PIC where more than one pilot is required.`

**`G4`** (C-16)

- Summary: `Commercial or ATP holders rated in the aircraft, performing supervised PIC duties in an approved PIC training program; the supervising PIC logs and certifies it.`
- Set 61.51 (e)(1)(iv)(A): `holds a commercial or airline transport pilot certificate and aircraft rating that is appropriate to the category and class`
- Set 61.51 (e)(1)(iv)(D): `certifies the pilot in command training in the pilot's logbook and attests to that certification with his or her signature`

**`G8`** (C-17)

- Note: `A safety pilot required by the operating rules for simulated instrument flight is a required pilot crewmember, so FAA legal interpretations let a rated safety pilot log SIC time, or PIC time when acting as PIC. Second-in-command time in an aircraft that needs only one pilot can also be logged in an approved second-in-command professional development program at a charter operator, and in some government operations, under rules not shown here.`

**`G9`** (room for C-8)

- Summary: remove it; the highlights already say it

**`G13`** (C-26)

- Set 61.1 (b)[Cross-country time](ii)(B): `more than 50 nautical miles from the original point of departure`

**`G15`** (C-8)

- Label: `Show your logbook on request; some pilots must carry it`
- Summary: `Sport pilots carry it, or other evidence of endorsements, on all flights; recreational pilots on certain solo flights; students on solo cross-countries.`
- Set 61.51 (i)(3): `A sport pilot must carry his or her logbook or other evidence of required authorized instructor endorsements on all flights.`
- Set 61.51 (i)(4): `must carry his or her logbook with the required authorized instructor endorsements on all solo flights`

## Card by card

"Kept" means the condition is in the label, summary or highlight. I read each whole section, including sibling paragraphs.

### P02

| Card | Rule read | Qualifiers | Result |
|---|---|---|---|
| L0 | 61.195 intro | Note implies everything else is shown | **P2** C-9 |
| L1 | 61.195(a) | Kept: 24 consecutive hours, flight training | OK |
| L2 | 61.195(b), (c) | Dropped: how narrow the exception is | **P1** C-2 |
| L3 | 61.195(c) | Kept: all three kinds. Dropped: (c)(1)(ii) conditions, (b) ratings in a twin | **P1** C-2 |
| L3x | 61.195(l) | Kept: airplane, category and class, "other" only. The (l)(2) alternative is left out (stricter) | OK |
| L4 | 61.195(d) | Kept: gave the review, tested the pilot. Solo limits missing | **P2** C-9 |
| L5 | 61.195(e) | Kept: instructor holds the type rating | OK |
| L6 | 61.195(f) | Kept: certificate or rating training, PIC, make and model | OK |
| L7 | 61.195(g), 91.109 | Dropped: dual controls | **P1** C-1 |
| L8g | 61.195(h)(1) | Kept: both routes. "Appropriate rating" is in the paragraph | OK |
| L8 | 61.195(h)(2) | Kept: all three routes, 80 percent. Dropped: "trained" | P3 C-18 |
| L9 | 61.195(i) | Kept | OK |

### P03

| Card | Rule read | Qualifiers | Result |
|---|---|---|---|
| R1 | 61.189(a) | Kept: each person, flight or ground | OK |
| R2 | 61.189(b) | Kept: date, kind, result. Dropped: name | P3 C-19 |
| R3 | 61.189(c) | Kept: at least 3 years | OK |
| R4 | 61.51(h)(2) | Dropped: expiration or recent experience end date | **P1** C-3 |
| R5 | 61.51(h)(1) | Kept: authorized instructor | OK |
| R6 | 61.51(e)(3) | Kept: "if rated" | OK |
| R7 | 61.51(g)(2) | Kept: actual conditions. "Only" is about instructing | OK |

### P05

| Card | Rule read | Qualifiers | Result |
|---|---|---|---|
| M0 | 61.191(a) | Kept. Note covers a non-airplane start | OK |
| A1 | 61.191, 61.185(b) | Kept: eligibility for the rating sought; only the fundamentals test is waived | OK |
| A3 | 61.183(f), 61.185(a), 61.39(a)(1) | Kept: 24 calendar months. Dropped: logged, authorized instructor | **P2** C-10 |
| A4 | 61.187(a), (b)(7), 61.183(g), 61.39(a)(6) | Kept: flight and ground training, authorized instructor, 2 calendar months | OK |
| A5 | 61.183(j) | Kept. Note says the text is unclear for this rating | OK |
| A6 | 61.183(h) | Kept: representative aircraft, training center course | P3 C-21 |
| A7 | App. G 3(a), 4(a) | Right paragraphs for the instrument instructor course | OK |
| A8 | 61.71(a) | Kept: certificate, 60 days, knowledge test | OK |
| M1 | 61.183(c)(2) | Kept: "or privileges" | OK |
| L1 | 61.195(c) | Summary says "instrument training"; label doesn't | P3 C-20 |
| B1 | 61.191 | As A1 | OK |
| B4 | 61.187(a), (b)(2), 61.183(g), 61.39(a)(6) | As A4 | OK |
| B5 | 61.183(j) | Kept: PIC, multiengine airplanes | OK |
| B6 | 61.183(h) | As A6 | P3 C-21 |
| B7 | App. F 3(a)(2), 4(a)(1) | Right paragraphs: additional rating, airplane | OK |
| B8 | 61.71(a) | As A8 | OK |
| M2 | 61.183(c) | Kept: certificate, class rating, instrument rating or privileges | OK |
| L3 | 61.195(f) | Kept: PIC, make and model, certificate or rating training | OK |
| LM | 61.195(c)(2) | Kept: both instructor ratings, pilot ratings | OK |

### P06

| Card | Rule read | Qualifiers | Result |
|---|---|---|---|
| D1 | 61.19(d) | Kept: both dates; issued, renewed or reinstated | OK; note P3 C-23 |
| D2 | 61.197(e) | Kept: before the expiration month | OK; note P3 C-23 |
| R1 | 61.197(a) | Kept: "only", preceding 24 calendar months | OK |
| R2 | 61.197(a)(1) to (3) | Kept: all three starting months | OK |
| O1 | 61.197(b)(1) | Kept: rating held or additional | OK |
| O2 | 61.197(b)(2) | Kept: documentation | OK |
| O3 | 61.197(b)(2)(i) | Kept: 5, 80 percent, first attempt. The 24 months are in R1 | OK |
| O4 | 61.197(b)(2)(ii) | Kept: Part 121 or 135, regular evaluation | OK |
| O5 | 61.197(b)(2)(iii) | Kept: approved, 3 calendar months | OK |
| O6 | 61.197(b)(2)(iv) | Kept: Armed Forces check. The aircraft condition is in the paragraph | OK |
| O7 | 61.197(b)(2)(v) | Kept: current, 12 months, 15 activities, 5 pilots, endorsements | OK |
| L1 | 61.197(c), (e) | Kept. Note covers 61.40 relief | OK |
| X1 | 61.199(a)(1) | Kept: application, 3 calendar months, both options | OK |
| X2 | 61.199(a)(2) | Kept: practical test only | OK |
| X3 | 61.199(a)(3) | Kept: 6 calendar months. Dropped: what the course must include | P3 C-22 |

### P07

| Card | Rule read | Qualifiers | Result |
|---|---|---|---|
| R0 | 61.56(c) | Kept: 24th calendar month. Exceptions in the note | OK; note P3 C-24 |
| F0 | 61.56(c)(1), 61.1 | Kept: rated aircraft, instructor meets 61.197 | OK |
| F1 | 61.56(a) | Kept: both hours, rules, maneuvers | OK |
| F2 | 61.56(b) | Kept: three flights, pattern altitude, flight hour only | OK |
| F3 | 61.56(f) | Kept: same period, both routes | OK |
| F4 | 61.56(c)(2), 61.195(d)(5) | Kept: gave the review. Note covers an unsatisfactory review; it matches AC 61-98E ¶4.4.1 | OK |
| F5 | 61.56(h) | Kept: instructor's discretion | OK |
| F6 | 61.56(i) | Kept: approved course, landings, rated aircraft | OK |
| LB | 61.195(b), (e) | Dropped: type rating | **P2** C-11 |
| LP | 61.23(a)(3)(ii), (b)(7), 91.109(c) | Kept: PIC or required crew. Dropped: safety pilot counts | **P2** C-12 |
| I0 | 61.57(d)(1) | Kept: more than six calendar months | OK |
| I1 | 61.57(d)(3) | Kept: "certain". Note matches AC 61-98E ¶5.1.1 | OK |
| I2 | 61.57(d)(1) | Kept: rating held | OK |
| I3 | 61.57(d)(2) | Kept: category, glider rule | P3 C-24 |
| I4 | 61.195(d)(6) | Kept: tested that pilot | OK |

### P08

| Card | Rule read | Qualifiers | Result |
|---|---|---|---|
| R0 | 61.31(c), (d), (m) | Kept: "if required", solo endorsement | OK |
| A1 | 61.31(e)(1) | Kept: logged, ground and flight, authorized instructor, one-time | OK |
| A2 | 61.1 | Kept: all three features, seaplanes | OK |
| B1 | 61.31(f)(1) | Kept: more than 200 hp per engine | P3 C-25 |
| X1 | 61.31(e)(2), (f)(2) | Dropped: in that kind of airplane, logged | **P1** C-5 |
| C1 | 61.31(g)(1) | Kept: whichever is lower, logged, endorsement | OK |
| C2 | 61.31(g)(2) | Kept: logged, decompression, proficient. Other subjects are in the paragraph | OK |
| C3 | 61.31(g)(3) | Dropped: in a pressurized aircraft | **P1** C-4 |
| D1 | 61.31(i)(1) | Kept: logged, all maneuvers, endorsement | OK |
| D2 | 61.31(i)(2) | Kept: logged, date | OK |
| E1 | 61.31(h) | Kept: training, proficiency endorsement | OK |

### P11

| Card | Rule read | Qualifiers | Result |
|---|---|---|---|
| P0 | 61.113(a) | Kept: both bans | OK |
| P1 | 61.113(b) | Kept: incidental, no passengers or property for hire | OK |
| P2 | 61.113(c) | Kept: pro rata, four expenses. Note covers common purpose | OK |
| P3 | 61.113(d), 91.146 | Kept: 500 hours. Dropped: all operating conditions | **P2** C-14 |
| P4 | 61.113(e) | Kept: expenses, sanctioned and directed | OK |
| P5 | 61.113(f) | Kept: salesman, 200 logged hours | OK |
| P6 | 61.113(g), 61.69 | Dropped: every towing requirement | **P2** C-15 |
| P7 | 61.113(h) | Kept: aircraft, 100 hours PIC, procedures | OK |
| P8 | 61.113(i), 61.23(c)(3) | Kept: aircraft and flight limits. Dropped: who can't use it | **P1** C-6 |

### P13

| Card | Rule read | Qualifiers | Result |
|---|---|---|---|
| N1 | 61.56(c) | Kept: as PIC, 24th calendar month, endorsed | OK |
| N2 | 61.56(a) | Kept: both hours | OK |
| N3 | 61.56(d) | Kept: who gives it, the period. Dropped: passed | **P1** C-7 |
| N4 | 61.56(e) | Kept: completed. Period only by "so does" | P3 C-26 |
| N5 | 61.56(g) | Kept: current solo endorsement. Dropped: undergoing training | P3 C-26 |
| N6 | 61.57(a), (e) | Kept: multi-pilot aircraft, sole manipulator, type, tailwheel. Exceptions left out (stricter) | OK |
| N7 | 61.57(b), (e) | Kept: period, full stop, 90 days, category, class and type | OK |

### P35

| Card | Rule read | Qualifiers | Result |
|---|---|---|---|
| G0 | 61.51(a) | Kept | OK |
| G1 | 61.51(b) | Kept: all items | OK |
| G2 | 61.51(d) | Kept: sole occupant. Airship exception left out (stricter) | OK |
| G3 | 61.51(e)(1)(i) to (iii) | Kept: rated, sole occupant, acts as PIC | OK |
| G4 | 61.51(e)(1)(iv) | Dropped: aircraft rating, supervising PIC certifies | **P2** C-16 |
| G5 | 61.51(e)(3) | Kept: "if rated" | OK |
| G7 | 61.51(e)(2) | Kept: "if rated", acting as PIC | OK |
| G6 | 61.51(e)(4) | Kept: sole occupant, endorsement, in training | OK |
| G8 | 61.51(f) | Kept: qualified, more than one pilot. Dropped: (f)(3), (f)(4) | **P2** C-17 |
| G9 | 61.51(g)(1), (2) | Kept: "solely", actual conditions for instructors | OK |
| G10 | 61.51(g)(3) | Kept: location, type, safety pilot | OK |
| G11 | 61.51(g)(4), (5) | Kept: instructor present and signs; recency record | OK |
| G12 | 61.51(h) | Kept: every item, including the date | OK until March 1, 2027 (C-3) |
| G13 | 61.1 cross-country time | Kept: landing, navigation, more than 50 nm. Note matches (iii), (v) to (vii) | P3 C-26 |
| G14 | 61.51(j) | Kept: "certain" foreign, military, public | OK |
| G15 | 61.51(i) | Kept: students. Dropped: sport and recreational pilots | **P1** C-8 |

None of these nine pathways has a decision node. No other pathway embeds them, so these fixes don't change P26.

## Mechanics

| Check | Result |
|---|---|
| Existing highlights in the nine files (256), own script | All exact, in active sections, and unique apart from P08 A2 (see above) |
| Compiler on `main`, all 35 pathways | 0 errors |
| Compiler on the scratch copy with every fix | 0 errors |
| Every section cited here or used in a fix, pack 21 against the eCFR of 12/22/2026 | All pack text is in the eCFR. Tables were not compared; no card here cites one |

## Before publishing the fixes

- The changed cards need an independent check against the whole section. I wrote this text, so I shouldn't sign it.
- Several citations change, so the expected graphs in the app repo's `docs/PATHWAY-GOLD.md` need regenerating.
- **Outside this audit, not reviewed:** P04 R2 and P12 D4 have the C-12 gap: they say no medical is needed unless PIC or required crew, without saying that a safety pilot is required crew.

## Not verified

- The app: no build or simulator run. Layout, VoiceOver and PDF length are unchecked. The fixes add 4 cards and 56 highlights.
- The FAA legal interpretations mentioned in the P11 and P35 notes. I didn't look them up.
- C-12 rests on 91.109(c)(1) and the studio's existing reading that a safety pilot is a required crewmember. No single paragraph says so for instructors.
- Routing: I didn't test which questions open these charts. "Routing question" means it is listed in the pathway file.
- No flight instructor has reviewed this.
