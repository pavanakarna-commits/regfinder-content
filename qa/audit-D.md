# Audit D: P12, P14, P15, P16, P17, P19, P20, P21, P22, P23, P25

- **QA:** studio QA (qa-engineer agent). I wrote none of this content. Earlier sign-offs were not relied on.
- **Date:** 2026-12-28. **Content:** `main` @ `8d86354`. **Pack:** 21, opened read-only.
- **Method:** I read every cited section in full, with sibling paragraphs, tables and headings, then every card, summary, note and decision against it.
- `check` blocks and pathways are untouched. No build or simulator was run.

## Sign-off

| Pathway | Decision | P1 | P2 | P3 |
|---|---|---|---|---|
| P12 v6 Medical | **FAIL** | 2 (D-1, D-2) | 4 (D-4, D-5, D-6, D-11) | 3 |
| P14 v3 VFR minimums, airspace | **FAIL** | 1 (D-3) | 0 | 4 |
| P15 v3 Airworthiness | **PASS** | 0 | 1 (D-7) | 2 |
| P16 v4 Preflight, fuel, alcohol | **PASS** | 0 | 0 | 4 |
| P17 v4 NTSB reporting | **PASS** | 0 | 1 (D-8) | 3 |
| P19 v6 Instrument currency | **PASS** | 0 | 0 | 1 |
| P20 v3 IFR fuel, alternate | **PASS** | 0 | 0 | 2 |
| P21 v3 IFR takeoff, landing | **PASS** | 0 | 0 | 1 |
| P22 v2 Lost communications | **PASS** | 0 | 0 | 1 |
| P23 v3 IFR equipment, checks | **PASS** | 0 | 0 | 3 |
| P25 v2 Commercial privileges | **FAIL** | 1 (D-1) | 0 | 2 |

Three separate P1 errors; D-1 is in two pathways. P1 blocks sign-off. P2 should go in the same edit. P3 is optional. A PASS covers this commit only.

## Mechanics

| Check | Result |
|---|---|
| Highlights in the 11 pathways (377), own script | All exact; each is unique or has a valid occurrence number |
| Table highlights, traced to row and column | All in the right row for their card |
| All 47 sections cited here or in the fixes, pack against the live eCFR of 12/22/2026 | Same text, including the values in table cells |
| Compiler, `main`, 35 pathways | 0 errors |
| Compiler, all fixes below applied together to a scratch copy | 0 errors. No label over 60 characters. Longest summary 200 words (P15) |

None of the 11 is embedded in another pathway, so these fixes change nothing else.

## Findings

Exact replacements are in the appendix, by finding number.

### P1

**D-1. P12 `D2` and P25 `K2`: a balloon pilot flying for hire is told no second-class medical is needed.** P12 says "commercial (not balloon or glider)" and P25 says "other than in a balloon or glider". Both rest on 61.23(a)(2)(ii) alone. The next paragraph, (a)(2)(iii), requires a second-class medical for "privileges of a commercial pilot certificate with a balloon class rating for compensation or hire". The only exception is giving flight training ((b)(5)). A balloon ride pilot could fly passengers without a medical on the strength of either card.

**D-2. P12 `D9b`: "BasicMed: who can't use it" leaves out the listed medical conditions.** The card gives only suspension, revocation, withdrawal and denial. 68.9(a) also requires a completed special issuance for certain mental health, neurological and heart conditions, such as heart attack, epilepsy and bipolar disorder. A pilot who had a heart attack after the last medical would pass every test on the chart. Nothing on it mentions 61.23(c)(3)(i)(E) either: a pilot diagnosed with a condition that may affect flying must be under a physician's care. **Fix:** new card `D9c` with a note listing the conditions, and a `D9b` label that no longer reads as the full list.

**D-3. P14 `W`, `WG1`, `WG2`, `WX1`: no sign that student, sport and recreational pilots have higher minimums.** The chart gives 1 mile by day in Class G, and 1 mile in the night pattern. A student pilot may not act as PIC below 3 miles by day or 5 at night (61.89(a)(6)). The 3-mile limit also applies to recreational pilots (61.101(e)(9)) and sport pilots (61.315(c)(12)). The chart names these pilots for Class B, so its silence here reads as "same for everyone". The cards state 91.155 itself correctly, which makes this the closest call of the three. I rate it P1 because students are core users and the limit is a weather minimum. **Fix:** new card `WX4`.

### P2

**D-4. P12 `D5`: the 6-month limit is given only for ATP PIC.** Row (1)(ii) of the 61.23(d) table also covers Part 121 pilots who have reached 60, and second-in-command in flag or supplemental operations requiring three or more pilots. `D1` tells those pilots they need first class. A 62-year-old airline first officer could then read `D5b` as giving 12 months.

**D-5. P12 `D5b`, `D6b`: the durations aren't tied to an operation.** The labels say "keeps covering lower privileges", there is no summary, and the highlights show "12th month", "60th month" and "24th month" without saying which is for what. A commercial pilot under 40 could take 60 months. **Fix:** labels that name the operation, and the operation column highlighted.

**D-6. P12 `D3`: practical tests are missing from the decision.** 61.23(a)(3)(iii) requires at least a third-class medical (or BasicMed) to take a practical test in an aircraft, including for a flight instructor certificate. `D4` tells an instructor not acting as PIC that none is needed, so an instructor applicant could arrive without one.

**D-7. P15 `A4n`: two conditions for flying without an MEL are cut off.** Removed equipment also needs "the maintenance recorded" (91.213(d)(3)(i)); the highlight stops just before those words. The no-hazard decision must come from a pilot or mechanic who is "certificated and appropriately rated" ((d)(4)); the card says "a pilot or mechanic".

**D-8. P17 `K7`: nothing about recording the scene before moving wreckage.** 830.10(c) requires sketches, notes and photographs of the original positions, if possible, when wreckage must be moved. Two of the three reasons for moving it are in the summary but not highlighted.

**D-11. P12 `D4`: an instructor acting as safety pilot needs a medical, and the card doesn't say so.** Simulated instrument flight may not be conducted without a safety pilot (91.109(c)(1)), so an instructor in that seat for hood work is required crew. The no-medical rule in 61.23(b)(7) then doesn't apply, and the instructor needs a medical certificate or BasicMed. The summary does say "or required crew", but the label doesn't, and the note explains only the PIC case. The P19 `I6` note already has this right. **Fix:** label, 91.109(c) highlights and note.

### P3

| No. | Card | Issue |
|---|---|---|
| D-9 | P12 `D1` | "Three-pilot": the rule says three or more |
| D-10 | P12 `D11` | "Has reason to know" isn't highlighted for (a)(1) |
| D-12 | P12 `G` | Say that sport, glider, balloon and military pilots have other rules |
| D-13 | P14 `WX1` | The highlight omits which aircraft: airplane, powered parachute, weight-shift-control |
| D-14 | P14 `W` note | Say that helicopters' lower Class G minimums aren't charted |
| D-15 | P14 `NE` | "What each class requires" omits Class E and G, where a towered airport needs radio contact (91.126(d), 91.127(c)) |
| D-16 | P14 `ND` note | Using your call sign establishes contact, but AIM 3-2-4 also shows "remain outside" with a call sign |
| D-17 | P15 `A4m` | The records entry for the inoperative item (91.213(a)(4)) is missing |
| D-18 | P15 `A8` | Tests after opening the static system or working on the transponder are missing |
| D-19 | P16 `F2` | ATC delays are in the summary but not highlighted |
| D-20 | P16 `F4r` | Wind, forecast and normal cruising speed are given for airplanes but not rotorcraft |
| D-21 | P16 `F7` | The medical patient exception goes with drugs, not intoxication |
| D-22 | P16 `F8` | Drug test results on request (91.17(d)) are missing |
| D-23 | P17 `K2` | "Over 48 hours within 7 days": the stay must start within 7 days. A death counts within 30 days |
| D-24 | P17 `K4` | Loss of more than half the cockpit displays applies to light glass-cockpit aircraft and isn't highlighted |
| D-25 | P17 `K8` | The crewmember statement (830.15(b)) is missing |
| D-26 | P19 `I2` | The tasks must be done in simulated instrument conditions |
| D-27 | P20 `R3` | The highlights omit "precision" and "nonprecision" |
| D-28 | P20 `R4` | "Plus the alternate" should be "plus any required alternate" |
| D-29 | P21 `T3` note | The touchdown zone condition for Parts 121 and 135 is missing |
| D-30 | P22 `C4` | The ETA isn't highlighted for the second case |
| D-31 | P23 `Q2` | The airway check is only for when no airborne checkpoint is available; dual receivers must be independent |
| D-32 | P23 `Q3` | The repair station's own log entry is missing |
| D-33 | P23 `Q4` | Label should say calendar months; test after opening the static system is missing |
| D-34 | P25 `K5` | "With the appropriate rating" isn't highlighted |
| D-35 | P25 `K2` note | "BasicMed is for private pilot privileges": it also covers instructing as PIC |

## Coming up

A final rule (91 FR 72397) revises 91.403, 91.409 and others on **2027-01-11**. The P15 `A6` note describes it correctly, and the highlights on `A6` and `A7` survive word for word. P15 needs its planned re-check then.

## Card by card

"OK" means the label, summary, highlights and any note match the whole section, and every condition that matters is shown.

**P12 v6**

| Card | Rule read | Result |
|---|---|---|
| G | 61.23(a), (b), (c) | D-6 (P2), D-12 (P3) |
| D1 | 61.23(a)(1) | D-9 (P3) |
| D2 | 61.23(a)(2), (b)(5) | **D-1 (P1)** |
| D3 | 61.23(a)(3) | D-6 (P2) |
| D4 | 61.23(b)(7), (8), 91.109(c) | D-11 (P2) |
| D5 | 61.23(d) table, rows (1)(i), (ii) | D-4 (P2) |
| D5b | Rows (1)(iii) to (v) | D-5 (P2) |
| D6 | Row (2)(i) | OK |
| D6b | Rows (2)(ii), (iii) | D-5 (P2) |
| D7 | Rows (3)(i), (ii) | OK |
| D8 | 61.113(i) | OK. 7 occupants, 6 passengers, 12,500 lb, 18,000 ft MSL and 250 knots indicated all correct. The large-helicopter bar is left to the opened paragraph |
| D9b | 61.23(c)(3)(ii) to (iv), 68.9 | **D-2 (P1)** |
| D9 | 61.23(c)(3)(i), 68.3 | OK. Calendar months kept |
| D10 | 68.3, 68.5, 68.7, 61.113(i)(3) | OK |
| D11 | 61.53 | D-10 (P3) |

**P14 v3**

| Card | Rule read | Result |
|---|---|---|
| W | 91.155(a), (b) | **D-3 (P1)**. Note: D-14 (P3) |
| WA | 91.135 | OK |
| WB | 91.155(a), Class B row | OK |
| WC | Class C and D rows | OK |
| WE | Class E, less than 10,000 ft MSL | OK |
| WG1 | Class G, 1,200 ft AGL or less | Numbers OK, day and night. **D-3** |
| WG2 | Class G above 1,200 ft AGL, below 10,000 ft MSL | Numbers OK. **D-3** |
| WH | Class E and G rows at or above 10,000 ft MSL | OK. AGL condition kept for Class G |
| WX1 | 91.155(b)(2) | D-13 (P3). **D-3** |
| WX2 | 91.155(c), (d) | OK |
| WX3 | 91.157; Part 91 App. D Section 3 | OK, with its note. Alaska exception left out (stricter) |
| NE | 91.126 to 91.135 | D-15 (P3) |
| NA | 91.135 | OK |
| NB | 91.131; App. D Section 4 | OK, with its note |
| NC | 91.130 | OK |
| ND | 91.129; AIM 3-2-4 | OK. Note: D-16 (P3) |

**P15 v3**

| Card | Rule read | Result |
|---|---|---|
| A1 | 91.7 | OK |
| A2 | 91.203 | OK, with its note |
| A2b | 91.9 | OK |
| A3 | 91.205(b) to (d) | OK |
| A3d | 91.205(a), (b) | OK. Highlights part of the list; the label says "the listed instruments" |
| A3n | 91.205(c) | OK |
| A3i | 91.205(d) | OK |
| A4 | 91.213 | OK |
| A4m | 91.213(a) to (c) | D-17 (P3) |
| A4n | 91.213(d) | D-7 (P2). Note OK |
| A4e | 91.213(e) | OK |
| A5 | 91.403(a) | OK |
| A6 | 91.409(a), (c) to (e) | OK, with its note |
| A7 | 91.409(b) | OK, with its note. "That person provides" and the 10-hour rule kept |
| A8 | 91.411, 91.413 | D-18 (P3) |
| A9 | 91.207 | OK |
| A10 | 91.417 | OK |

**P16 v4**

| Card | Rule read | Result |
|---|---|---|
| F1 | 91.103 | OK |
| F2 | 91.103(a) | D-19 (P3). Note OK |
| F3 | 91.103(b) | OK |
| FD | 91.151 | OK |
| F4a | 91.151(a) | OK. 30 minutes day, 45 night |
| F4r | 91.151(b) | D-20 (P3) |
| F5 | 91.17(a); AIM 8-1-1 | OK, with its note. 8 hours, influence and 0.04 each stand alone |
| F6 | 91.17(a)(3) | OK, with its note |
| F7 | 91.17(b) | D-21 (P3) |
| F8 | 91.17(c), (d) | D-22 (P3) |

**P17 v4**

| Card | Rule read | Result |
|---|---|---|
| K1 | 830.5 | OK, with its note |
| KT | 830.5(a), (b) | OK |
| K2 | 830.2, 830.5(a) | D-23 (P3) |
| K4 | 830.5(a)(1) to (12) | D-24 (P3). Says other events are listed. Note OK |
| K5 | 830.5(b) | OK |
| K3 | 830.2, substantial damage | OK, with its note |
| K6 | 830.6 | OK |
| K7 | 830.10 | D-8 (P2) |
| K8 | 830.15 | D-25 (P3) |

**P19 v6**

| Card | Rule read | Result |
|---|---|---|
| I1 | 61.57(c)(1) | OK. Calendar months before the month of the flight kept |
| I6 | 61.57(c), 91.109(c) | OK, with its note. Observer and throwover-wheel options left out (stricter) |
| I1b | 61.57(c)(1)(iii) | OK |
| I2 | 61.57(c)(2) | D-26 (P3) |
| I3 | 61.57(d)(1) | OK |
| I4 | 61.57(d)(1), (2) | OK |
| I5 | 61.57(d)(3), 61.195(d)(6); AC 61-98E 5.1.1 | OK, with its note |

**P20 v3**

| Card | Rule read | Result |
|---|---|---|
| R1 | 91.167(a) | OK. Helicopter 30 minutes kept |
| R2 | 91.167(b), 91.169(b) | OK |
| R2a | 91.169(b) | OK, with its note |
| R2b | 91.169(a)(2) | OK |
| R3 | 91.169(c) | D-27 (P3). Note OK |
| R4 | 91.169(a) | D-28 (P3) |
| R5 | 91.169(d) | OK |

**P21 v3**

| Card | Rule read | Result |
|---|---|---|
| T1 | 91.175(a) | OK |
| T2 | 91.175(b) | OK |
| T3 | 91.175(c) | OK. Note: D-29 (P3) |
| T3v | 91.175(c)(3)(ii) to (x) | OK |
| T4 | 91.175(c)(3)(i) | OK. Red terminating or side row bars kept |
| T5 | 91.175(d) | OK, with its note |
| T6 | 91.175(e) | OK. Normal-bank exception kept |
| T7 | 91.175(f) | OK, with its note. Limited to the listed operators |
| T8 | 91.175(h) | OK |

**P22 v2**

| Card | Rule read | Result |
|---|---|---|
| C0 | 91.185(a) | OK |
| C1 | 91.185(b) | OK, with its note. Also covers VFR conditions met later |
| C2 | 91.185(c)(1) | OK. Order and conditions kept |
| C3 | 91.185(c)(2) | OK, with its note |
| C4 | 91.185(c)(3) | D-30 (P3). Both cases correct |

**P23 v3**

| Card | Rule read | Result |
|---|---|---|
| Q1 | 91.205(a), (d) | OK, with its note |
| Q1b | 91.205(e) | OK |
| Q2 | 91.171(a) to (c) | D-31 (P3). 30 days, 4, 6 and 4 degrees correct. Note OK |
| Q3 | 91.171(d) | D-32 (P3) |
| Q4 | 91.411 | D-33 (P3) |
| Q5 | 91.413 | OK |
| Q6 | 91.187 | OK |

**P25 v2**

| Card | Rule read | Result |
|---|---|---|
| K0 | 61.133(a)(1) | OK |
| K1 | 61.133(b)(1) | OK. 50 nm or night; same category and class kept |
| K2 | 61.23(a)(2), (b)(5) | **D-1 (P1)**. Note: D-35 (P3) |
| K3 | 119.5(g), (k) | OK. Note: see "Not verified" |
| K4 | 119.1(e), 91.147 | OK, with its note |
| K5 | 61.3(d)(2), (3) | D-34 (P3) |

## Not verified

- The app: rendering, VoiceOver, PDF length and how the longer P12 chart looks on a phone.
- AC 120-12A, named in the P25 `K3` note. The FAA address I tried returned 404, so I couldn't check the note against it.
- "Examiners generally expect the full list" (P16 `F2` note). It is a practice claim with no source in the pack.
- FAA legal interpretations. None is in the pack.
- No flight instructor has reviewed this.

## Appendix: exact replacements

Each block replaces the whole card with that id, or adds it where marked new. Cards appear once, with every finding that changes them. P15 `A2` and `A6` and P25 `K0` and `K3` are shortened only to stay within 200 words; no condition is lost, and the label or highlight still shows each one.

### P12

**`D1`** (D-9)

```json
{"id": "D1", "kind": "requirement",
 "label": "First class: ATP PIC; some airline SIC; age 60+",
 "summary": "First class: ATP pilot-in-command, flag or supplemental SIC with three or more pilots, and airline pilots 60 or older.",
 "cites": [
  {"key": "14 CFR 61.23", "path": "(a)(1)", "spans": [{"text": "first-class medical certificate"}]},
  {"key": "14 CFR 61.23", "path": "(a)(1)(i)", "spans": [{"text": "When exercising the pilot-in-command privileges of an airline transport pilot certificate;"}]},
  {"key": "14 CFR 61.23", "path": "(a)(1)(ii)", "spans": [{"text": "flag or supplemental operation"}, {"text": "requires three or more pilots"}]},
  {"key": "14 CFR 61.23", "path": "(a)(1)(iii)", "spans": [{"text": "required pilot flightcrew member"}, {"text": "reached his or her 60th birthday"}]}
 ]}
```

**`D2`** (D-1)

```json
{"id": "D2", "kind": "requirement",
 "label": "Second class: commercial and airline SIC",
 "summary": "Second class: commercial, except in a glider (in a balloon, only for compensation or hire other than flight training), and other airline SIC.",
 "cites": [
  {"key": "14 CFR 61.23", "path": "(a)(2)", "spans": [{"text": "second class medical certificate"}]},
  {"key": "14 CFR 61.23", "path": "(a)(2)(ii)", "spans": [{"text": "Privileges of a commercial pilot certificate in an aircraft other than a balloon or glider"}]},
  {"key": "14 CFR 61.23", "path": "(a)(2)(i)", "spans": [{"text": "Second-in-command privileges of an airline transport pilot certificate in part 121"}, {"text": "other than operations specified in paragraph (a)(1)(ii) of this section"}]},
  {"key": "14 CFR 61.23", "path": "(a)(2)(iii)", "spans": [{"text": "Except as provided in paragraph (b)(5) of this section"}, {"text": "commercial pilot certificate with a balloon class rating for compensation or hire"}]},
  {"key": "14 CFR 61.23", "path": "(b)(5)", "spans": [{"text": "if the person is providing flight training"}]}
 ]}
```

**`D3`** (D-6)

```json
{"id": "D3", "kind": "requirement",
 "label": "Third class: student, private, CFI as PIC, checkrides",
 "summary": "Third class: student, recreational, private, instructing as PIC, and practical tests in an aircraft, unless on BasicMed.",
 "cites": [
  {"key": "14 CFR 61.23", "path": "(a)(3)", "spans": [{"text": "third-class medical certificate"}]},
  {"key": "14 CFR 61.23", "path": "(a)(3)(i)", "spans": [{"text": "private pilot certificate, recreational pilot certificate, or student pilot certificate"}]},
  {"key": "14 CFR 61.23", "path": "(a)(3)(ii)", "spans": [{"text": "acting as the pilot in command or as a required flightcrew member"}]},
  {"key": "14 CFR 61.23", "path": "(a)(3)(iii)", "spans": [{"text": "When taking a practical test in an aircraft"}, {"text": "commercial pilot, or airline transport pilot certificate, or for a flight instructor certificate"}]}
 ]}
```

**`D4`** (D-11)

```json
{"id": "D4", "kind": "requirement",
 "label": "No medical: CFI not PIC or safety pilot, ground instructor",
 "summary": "None: instructing while not PIC or required crew, or ground instructing.",
 "cites": [
  {"key": "14 CFR 61.23", "path": "(b)(7)", "spans": [{"text": "not acting as pilot in command or serving as a required pilot flight crewmember"}]},
  {"key": "14 CFR 61.23", "path": "(b)(8)", "spans": [{"text": "ground instructor certificate"}]},
  {"key": "14 CFR 91.109", "path": "(c)", "spans": [{"text": "No person may operate a civil aircraft in simulated instrument flight unless"}]},
  {"key": "14 CFR 91.109", "path": "(c)(1)", "spans": [{"text": "occupied by a safety pilot"}]}
 ]}
```

**`D5`** (D-4)

```json
{"id": "D5", "kind": "requirement",
 "label": "How long first class lasts",
 "summary": "First-class jobs: 12 calendar months if under 40 at the exam, else 6.",
 "cites": [
  {"key": "14 CFR 61.23", "path": "(d)", "spans": [{"text": "(i) Under age 40", "occurrence": 1}, {"text": "12th month after the month of the date of examination", "occurrence": 1}, {"text": "6th month after the month of the date of examination", "occurrence": 1}]},
  {"key": "14 CFR 61.23", "path": "(d)", "spans": [{"text": "(ii) Age 40 or older", "occurrence": 1}, {"text": "for a pilot flightcrew member in part 121 operations who has reached his or her 60th birthday"}]}
 ]}
```

**`D5b`** (D-5)

```json
{"id": "D5b", "kind": "requirement",
 "label": "First class: commercial 12 months; private 60, 24 at 40+",
 "cites": [
  {"key": "14 CFR 61.23", "path": "(d)", "spans": [{"text": "(iii) Any age", "occurrence": 1}, {"text": "a commercial pilot certificate (other than a commercial pilot certificate with a balloon rating when conducting flight training)", "occurrence": 1}, {"text": "12th month after the month of the date of examination", "occurrence": 2}]},
  {"key": "14 CFR 61.23", "path": "(d)", "spans": [{"text": "(iv) Under age 40"}, {"text": "a recreational pilot certificate, a private pilot certificate", "occurrence": 1}, {"text": "60th month after the month of the date of examination", "occurrence": 1}]},
  {"key": "14 CFR 61.23", "path": "(d)", "spans": [{"text": "(v) Age 40 or older"}, {"text": "24th month after the month of the date of examination", "occurrence": 1}]}
 ]}
```

**`D6b`** (D-5)

```json
{"id": "D6b", "kind": "requirement",
 "label": "Second class: private use 60 months; 24 if 40+ at exam",
 "cites": [
  {"key": "14 CFR 61.23", "path": "(d)", "spans": [{"text": "(ii) Under age 40"}, {"text": "a recreational pilot certificate, a private pilot certificate", "occurrence": 3}, {"text": "60th month after the month of the date of examination", "occurrence": 2}]},
  {"key": "14 CFR 61.23", "path": "(d)", "spans": [{"text": "(iii) Age 40 or older"}, {"text": "24th month after the month of the date of examination", "occurrence": 2}]}
 ]}
```

**`D9b`** (D-2)

```json
{"id": "D9b", "kind": "requirement",
 "label": "BasicMed: not after a denial, suspension or revocation",
 "summary": "Not if the last medical was suspended or revoked, a special issuance withdrawn, or an application denied.",
 "cites": [
  {"key": "14 CFR 61.23", "path": "(c)(3)(ii)(B)", "spans": [{"text": "May be expired; and"}]},
  {"key": "14 CFR 61.23", "path": "(c)(3)(ii)(C)", "spans": [{"text": "Cannot have been suspended or revoked."}]},
  {"key": "14 CFR 61.23", "path": "(c)(3)(iii)", "spans": [{"text": "Special Issuance of a Medical Certificate cannot have been withdrawn"}]},
  {"key": "14 CFR 61.23", "path": "(c)(3)(iv)", "spans": [{"text": "cannot have been completed and denied"}]}
 ]}
```

**`D9c`** (D-2; new card)

```json
{"id": "D9c", "kind": "requirement",
 "label": "BasicMed: some conditions need a special issuance first",
 "summary": "With certain mental health, neurological or heart conditions, complete the special issuance process first; be under a physician's care for any condition that may affect flying.",
 "cites": [
  {"key": "14 CFR 68.9", "path": "(a)", "spans": [{"text": "must have completed the process for obtaining an Authorization for Special Issuance of a Medical Certificate for each of the following"}]},
  {"key": "14 CFR 68.9", "path": "(a)(1)", "spans": [{"text": "A mental health disorder, limited to an established medical history or clinical diagnosis"}]},
  {"key": "14 CFR 68.9", "path": "(a)(2)", "spans": [{"text": "A neurological disorder, limited to an established medical history or clinical diagnosis"}]},
  {"key": "14 CFR 68.9", "path": "(a)(3)", "spans": [{"text": "A cardiovascular condition, limited to a one-time special issuance for each diagnosis"}]},
  {"key": "14 CFR 61.23", "path": "(c)(3)(i)(E)", "spans": [{"text": "diagnosed with any medical condition that may impact the ability of the individual to fly"}, {"text": "under the care and treatment of a State-licensed physician"}]}
 ]}
```

**`D11`** (D-10)

```json
{"id": "D11", "kind": "limit",
 "label": "Medical deficiency: don't fly",
 "summary": "Don't act as PIC or crew with a known condition or treatment that fails your medical or makes flying unsafe.",
 "cites": [
  {"key": "14 CFR 61.53", "path": "(a)(1)", "spans": [{"text": "Knows or has reason to know of"}, {"text": "unable to meet the requirements for the medical certificate"}]},
  {"key": "14 CFR 61.53", "path": "(a)(2)", "spans": [{"text": "Is taking medication"}, {"text": "results in the person being unable to meet the requirements"}]},
  {"key": "14 CFR 61.53", "path": "(b)", "spans": [{"text": "knows or has reason to know of any medical condition that would make the person unable to operate the aircraft in a safe manner"}]}
 ]}
```

New edges: `[["D8", "D9c"]]`

**Note on `D4`** (D-11): "If the person receiving instruction can't act as pilot in command (for example a student pilot not endorsed for that flight, or a pilot not rated or not current for it), the instructor is pilot in command and needs a medical certificate or BasicMed. An instructor acting as safety pilot in simulated instrument flight is required crew and needs one too."

**Note on `D9c`** (D-2; new note): "The conditions listed are: a severe personality disorder shown by repeated overt acts, psychosis, bipolar disorder, or substance dependence within the previous 2 years; epilepsy, or an unexplained disturbance of consciousness or loss of nervous system control; and heart attack, coronary heart disease that has required treatment, heart valve replacement or heart replacement."

**Note on `G`** (D-12; new note): "Sport pilots, glider and balloon pilots, and military pilots have other medical rules that aren't charted here."

### P14

**`WX1`** (D-13)

```json
{"id": "WX1", "kind": "requirement",
 "label": "Class G night pattern within 1/2 mi of runway: 1 mi, clear",
 "cites": [
  {"key": "14 CFR 91.155", "path": "(b)", "spans": [{"text": "in Class G airspace below 1,200 feet above the surface"}]},
  {"key": "14 CFR 91.155", "path": "(b)(2)", "spans": [{"text": "not less than 1 statute mile during night hours"}, {"text": "within 1/2 mile of the runway"}, {"text": "you may operate an airplane, powered parachute, or weight-shift-control aircraft clear of clouds"}]}
 ]}
```

**`WX4`** (D-3; new card)

```json
{"id": "WX4", "kind": "limit",
 "label": "Student, sport, recreational: 3 mi; student at night: 5",
 "cites": [
  {"key": "14 CFR 61.89", "path": "(a)(6)", "spans": [{"text": "less than 3 statute miles during daylight hours or 5 statute miles at night"}]},
  {"key": "14 CFR 61.89", "path": "(a)(7)", "spans": [{"text": "cannot be made with visual reference to the surface"}]},
  {"key": "14 CFR 61.101", "path": "(e)(9)", "spans": [{"text": "the flight or surface visibility is less than 3 statute miles"}]},
  {"key": "14 CFR 61.315", "path": "(c)(12)", "spans": [{"text": "the flight or surface visibility is less than 3 statute miles"}]}
 ]}
```

New edges: `[["W", "WX4"]]`

**Note on `ND`** (D-16): "The rule doesn't say what counts as establishing two-way radio communications. FAA guidance (AIM) treats a controller's reply using your call sign as established; "stand by" with your call sign counts, while "aircraft calling, stand by" doesn't. If the controller tells you to remain outside, stay out. The same applies to Class C."

**Note on `W`** (D-14): "Night in the table is not defined here; 14 CFR 1.1 defines night as the time between the end of evening civil twilight and the beginning of morning civil twilight. Transponder and ADS-B Out are also required in other places (for example above 10,000 feet MSL and near Class B airports), which this chart doesn't cover. Helicopters have lower minimums in Class G at 1,200 feet above the surface or less, not charted here."

**Note on `NE`** (D-15; new note): "Class E and Class G aren't charted. An airport there with an operating control tower requires two-way radio contact before 4 nautical miles from it, up to 2,500 feet above the surface."

### P15

**`A2`** (word limit only)

```json
{"id": "A2", "kind": "requirement",
 "label": "Aboard: airworthiness and registration certificates",
 "summary": "It must carry a current, displayed airworthiness certificate and its registration.",
 "cites": [
  {"key": "14 CFR 91.203", "path": "(a)(1)", "spans": [{"text": "An appropriate and current airworthiness certificate."}]},
  {"key": "14 CFR 91.203", "path": "(a)(2)", "spans": [{"text": "An effective U.S. registration certificate issued to its owner"}]},
  {"key": "14 CFR 91.203", "path": "(b)", "spans": [{"text": "displayed at the cabin or cockpit entrance so that it is legible to passengers or crew"}]}
 ]}
```

**`A4m`** (D-17)

```json
{"id": "A4m", "kind": "requirement",
 "label": "With an approved MEL: follow its conditions, log the item",
 "cites": [
  {"key": "14 CFR 91.213", "path": "(a)(1)", "spans": [{"text": "An approved Minimum Equipment List exists for that aircraft."}]},
  {"key": "14 CFR 91.213", "path": "(a)(2)", "spans": [{"text": "The aircraft has within it a letter of authorization"}]},
  {"key": "14 CFR 91.213", "path": "(a)(5)", "spans": [{"text": "operated under all applicable conditions and limitations contained in the Minimum Equipment List"}]},
  {"key": "14 CFR 91.213", "path": "(a)(4)", "spans": [{"text": "must include an entry describing the inoperable instruments and equipment"}]}
 ]}
```

**`A4n`** (D-7)

```json
{"id": "A4n", "kind": "requirement",
 "label": "No MEL (not turbine airplanes): not required, placarded",
 "summary": "No MEL (not turbine airplanes): an inoperative item must be one that type certification, equipment lists, operating rules and ADs don't require, be removed or deactivated and placarded, with maintenance recorded, and be judged no hazard by an appropriately rated pilot or mechanic.",
 "cites": [
  {"key": "14 CFR 91.213", "path": "(d)", "spans": [{"text": "with inoperative instruments and equipment without an approved Minimum Equipment List provided"}]},
  {"key": "14 CFR 91.213", "path": "(d)(1)(i)", "spans": [{"text": "Rotorcraft, non-turbine-powered airplane, glider, lighter-than-air aircraft"}]},
  {"key": "14 CFR 91.213", "path": "(d)(2)(i)", "spans": [{"text": "Part of the VFR-day type certification instruments and equipment"}]},
  {"key": "14 CFR 91.213", "path": "(d)(2)(ii)", "spans": [{"text": "Indicated as required on the aircraft's equipment list"}]},
  {"key": "14 CFR 91.213", "path": "(d)(2)(iii)", "spans": [{"text": "Required by § 91.205 or any other rule of this part"}]},
  {"key": "14 CFR 91.213", "path": "(d)(2)(iv)", "spans": [{"text": "Required to be operational by an airworthiness directive;"}]},
  {"key": "14 CFR 91.213", "path": "(d)(3)(i)", "spans": [{"text": "Removed from the aircraft, the cockpit control placarded, and the maintenance recorded"}]},
  {"key": "14 CFR 91.213", "path": "(d)(3)(ii)", "spans": [{"text": "Deactivated and placarded"}, {"text": "involves maintenance, it must be accomplished and recorded"}]},
  {"key": "14 CFR 91.213", "path": "(d)(4)", "spans": [{"text": "a pilot, who is certificated and appropriately rated"}, {"text": "that the inoperative instrument or equipment does not constitute a hazard to the aircraft"}]}
 ]}
```

**`A6`** (word limit only)

```json
{"id": "A6", "kind": "requirement",
 "label": "Annual inspection within 12 calendar months",
 "summary": "Unless excepted, it needs an annual inspection within 12 calendar months.",
 "cites": [
  {"key": "14 CFR 91.409", "path": "(a)", "spans": [{"text": "Except as provided in paragraph (c) of this section"}, {"text": "within the preceding 12 calendar months, it has had"}]},
  {"key": "14 CFR 91.409", "path": "(a)(1)", "spans": [{"text": "An annual inspection in accordance with part 43 of this chapter"}]}
 ]}
```

**`A8`** (D-18)

```json
{"id": "A8", "kind": "requirement",
 "label": "Altimeter/static and transponder: 24 calendar months",
 "summary": "IFR in controlled airspace needs altimeter, static and altitude reporting tests within 24 calendar months; a transponder needs its own test within 24.",
 "cites": [
  {"key": "14 CFR 91.411", "path": "(a)", "spans": [{"text": "No person may operate an airplane, or helicopter, in controlled airspace under IFR unless"}]},
  {"key": "14 CFR 91.411", "path": "(a)(1)", "spans": [{"text": "Within the preceding 24 calendar months, each static pressure system, each altimeter instrument"}]},
  {"key": "14 CFR 91.413", "path": "(a)", "spans": [{"text": "within the preceding 24 calendar months, the ATC transponder has been tested and inspected"}]},
  {"key": "14 CFR 91.411", "path": "(a)(2)", "spans": [{"text": "following any opening and closing of the static pressure system, that system has been tested and inspected"}]},
  {"key": "14 CFR 91.413", "path": "(b)", "spans": [{"text": "Following any installation or maintenance on an ATC transponder where data correspondence error could be introduced"}]}
 ]}
```

### P16

**`F2`** (D-19)

```json
{"id": "F2", "kind": "requirement",
 "label": "IFR or away from the airport: weather, fuel, options",
 "summary": "For IFR or a flight not in the vicinity of an airport, that includes weather reports and forecasts, fuel requirements, alternatives if the flight can't be completed, and known ATC delays.",
 "cites": [
  {"key": "14 CFR 91.103", "path": "(a)", "spans": [{"text": "a flight not in the vicinity of an airport"}, {"text": "weather reports and forecasts, fuel requirements, alternatives available"}, {"text": "known traffic delays"}]}
 ]}
```

**`F4r`** (D-20)

```json
{"id": "F4r", "kind": "requirement",
 "label": "Rotorcraft, VFR: 20 minutes",
 "summary": "Rotorcraft: considering wind and forecast weather, the first point of intended landing plus 20 minutes at normal cruising speed.",
 "cites": [
  {"key": "14 CFR 91.151", "path": "(b)", "spans": [{"text": "(considering wind and forecast weather conditions)"}, {"text": "to the first point of intended landing"}, {"text": "assuming normal cruising speed, to fly after that for at least 20 minutes"}]}
 ]}
```

**`F7`** (D-21)

```json
{"id": "F7", "kind": "limit",
 "label": "No passengers who appear intoxicated",
 "summary": "Except in an emergency, don't carry anyone who appears intoxicated, or who appears under the influence of drugs unless a medical patient under proper care.",
 "cites": [
  {"key": "14 CFR 91.17", "path": "(b)", "spans": [{"text": "Except in an emergency"}, {"text": "may allow a person who appears to be intoxicated"}, {"text": "under the influence of drugs (except a medical patient under proper care)"}]}
 ]}
```

**`F8`** (D-22)

```json
{"id": "F8", "kind": "requirement",
 "label": "On request: alcohol test, alcohol and drug test results",
 "cites": [
  {"key": "14 CFR 91.17", "path": "(c)(1)", "spans": [{"text": "On request of a law enforcement officer, submit to a test"}]},
  {"key": "14 CFR 91.17", "path": "(c)(2)", "spans": [{"text": "the results of each test taken within 4 hours after acting or attempting to act as a crewmember"}]},
  {"key": "14 CFR 91.17", "path": "(d)", "spans": [{"text": "the results of each test taken within 4 hours after acting or attempting to act as a crewmember that indicates the presence of any drugs"}]}
 ]}
```

### P17

**`K2`** (D-23)

```json
{"id": "K2", "kind": "requirement",
 "label": "An accident: death, serious injury or substantial damage",
 "summary": "An accident: between boarding for flight and disembarking, someone is fatally or seriously injured (for example hospitalized over 48 hours, starting within 7 days, or a fracture, except simple ones of fingers, toes or nose), or the aircraft is substantially damaged.",
 "cites": [
  {"key": "49 CFR 830.5", "path": "(a)", "spans": [{"text": "An aircraft accident"}]},
  {"key": "49 CFR 830.2", "path": "[Aircraft accident]", "spans": [{"text": "between the time any person boards the aircraft with the intention of flight and all such persons have disembarked"}, {"text": "in which any person suffers death or serious injury, or in which the aircraft receives substantial damage"}]},
  {"key": "49 CFR 830.2", "path": "[Serious injury]", "spans": [{"text": "Requires hospitalization for more than 48 hours, commencing within 7 days"}, {"text": "results in a fracture of any bone (except simple fractures of fingers, toes, or nose)"}]},
  {"key": "49 CFR 830.2", "path": "[Substantial damage]", "spans": [{"text": "adversely affects the structural strength, performance, or flight characteristics of the aircraft"}]},
  {"key": "49 CFR 830.2", "path": "[Fatal injury]", "spans": [{"text": "any injury which results in death within 30 days of the accident"}]}
 ]}
```

**`K4`** (D-24)

```json
{"id": "K4", "kind": "requirement",
 "label": "A listed serious incident",
 "summary": "Listed serious incidents include a flight control failure, a required crewmember too ill or injured to perform duties, in-flight fire, collision in flight, damage to other property estimated over $25,000, a propeller blade released other than solely by ground contact, helicopter rotor blade damage needing major repair, and the other events listed.",
 "cites": [
  {"key": "49 CFR 830.5", "path": "(a)", "spans": [{"text": "any of the following listed serious incidents occur"}]},
  {"key": "49 CFR 830.5", "path": "(a)(1)", "spans": [{"text": "Flight control system malfunction or failure;"}]},
  {"key": "49 CFR 830.5", "path": "(a)(2)", "spans": [{"text": "Inability of any required flight crewmember to perform normal flight duties as a result of injury or illness;"}]},
  {"key": "49 CFR 830.5", "path": "(a)(4)", "spans": [{"text": "In-flight fire;"}]},
  {"key": "49 CFR 830.5", "path": "(a)(5)", "spans": [{"text": "Aircraft collision in flight;"}]},
  {"key": "49 CFR 830.5", "path": "(a)(6)", "spans": [{"text": "Damage to property, other than the aircraft, estimated to exceed $25,000"}]},
  {"key": "49 CFR 830.5", "path": "(a)(8)", "spans": [{"text": "Release of all or a portion of a propeller blade from an aircraft, excluding release caused solely by ground contact;"}]},
  {"key": "49 CFR 830.5", "path": "(a)(11)", "spans": [{"text": "Damage to helicopter tail or main rotor blades, including ground damage, that requires major repair or replacement of the blade(s);"}]},
  {"key": "49 CFR 830.5", "path": "(a)(9)", "spans": [{"text": "A complete loss of information, excluding flickering, from more than 50 percent of an aircraft's cockpit displays"}]}
 ]}
```

**`K7`** (D-8)

```json
{"id": "K7", "kind": "requirement",
 "label": "Preserve wreckage and records; photograph before moving",
 "summary": "Preserve wreckage, cargo and records; move them only as needed to free injured or trapped people or protect the wreckage or the public, first photographing if possible.",
 "cites": [
  {"key": "49 CFR 830.10", "path": "(a)", "spans": [{"text": "is responsible for preserving to the extent possible any aircraft wreckage"}]},
  {"key": "49 CFR 830.10", "path": "(b)", "spans": [{"text": "may not be disturbed or moved except to the extent necessary"}]},
  {"key": "49 CFR 830.10", "path": "(b)(1)", "spans": [{"text": "To remove persons injured or trapped;"}]},
  {"key": "49 CFR 830.10", "path": "(b)(2)", "spans": [{"text": "To protect the wreckage from further damage"}]},
  {"key": "49 CFR 830.10", "path": "(b)(3)", "spans": [{"text": "To protect the public from injury."}]},
  {"key": "49 CFR 830.10", "path": "(c)", "spans": [{"text": "sketches, descriptive notes, and photographs shall be made, if possible, of the original positions"}]}
 ]}
```

**`K8`** (D-25)

```json
{"id": "K8", "kind": "requirement",
 "label": "Written report within 10 days after an accident",
 "summary": "File the NTSB report within 10 days after an accident, or after 7 days if an overdue aircraft is still missing; for a listed incident, only if the NTSB asks.",
 "cites": [
  {"key": "49 CFR 830.15", "path": "(a)", "spans": [{"text": "within 10 days after an accident, or after 7 days if an overdue aircraft is still missing"}, {"text": "shall be filed only as requested by an authorized representative of the Board"}]},
  {"key": "49 CFR 830.15", "path": "(b)", "spans": [{"text": "Each crewmember, if physically able at the time the report is submitted, shall attach a statement"}]}
 ]}
```

### P19

**`I2`** (D-26)

```json
{"id": "I2", "kind": "requirement",
 "label": "Simulators and training devices count",
 "summary": "Simulators and training devices representing the category count, if the tasks are done in simulated instrument conditions.",
 "cites": [
  {"key": "14 CFR 61.57", "path": "(c)(2)", "spans": [{"text": "in a full flight simulator, flight training device, or aviation training device provided the device represents the category of aircraft"}, {"text": "performs the tasks and iterations in simulated instrument conditions"}]}
 ]}
```

### P20

**`R3`** (D-27)

```json
{"id": "R3", "kind": "requirement",
 "label": "Choosing the alternate: its forecast at your ETA",
 "summary": "An airport can be the alternate only if forecasts for your arrival there show its published alternate minimums or, if none, a 600-foot ceiling and 2 miles for a precision approach or 800 feet and 2 miles for a nonprecision approach; with no approach, enough to descend from the MEA and land under basic VFR. Helicopters differ.",
 "cites": [
  {"key": "14 CFR 91.169", "path": "(c)", "spans": [{"text": "at the estimated time of arrival at the alternate airport"}]},
  {"key": "14 CFR 91.169", "path": "(c)(1)(i)", "spans": [{"text": "The alternate airport minima specified in that procedure, or if none are specified the following standard approach minima"}]},
  {"key": "14 CFR 91.169", "path": "(c)(1)(i)(A)", "spans": [{"text": "For a precision approach procedure. Ceiling 600 feet and visibility 2 statute miles."}]},
  {"key": "14 CFR 91.169", "path": "(c)(1)(i)(B)", "spans": [{"text": "For a nonprecision approach procedure. Ceiling 800 feet and visibility 2 statute miles."}]},
  {"key": "14 CFR 91.169", "path": "(c)(2)", "spans": [{"text": "allowing descent from the MEA, approach, and landing under basic VFR"}]}
 ]}
```

**`R4`** (D-28)

```json
{"id": "R4", "kind": "requirement",
 "label": "IFR flight plan: VFR plan items, plus any required alternate",
 "cites": [
  {"key": "14 CFR 91.169", "path": "(a)", "spans": [{"text": "each person filing an IFR flight plan must include in it the following information"}]},
  {"key": "14 CFR 91.169", "path": "(a)(1)", "spans": [{"text": "Information required under § 91.153 (a) of this part;"}]}
 ]}
```

### P21

**Note on `T3`** (D-29): "Approaches using an enhanced flight vision system follow a different section, and Category II and III approaches have their own visual reference rules; neither is charted here. Airline and charter flights must also be able to touch down within the touchdown zone."

### P22

**`C4`** (D-30)

```json
{"id": "C4", "kind": "requirement",
 "label": "Leaving the clearance limit: EFC time or ETA",
 "summary": "If the clearance limit is where an approach begins, start descent or the approach as close as possible to the expect-further-clearance (EFC) time, or if none, the ETA based on the filed or amended time en route. If not, leave the limit at the EFC time (or on arrival if none), go to an approach fix and start down as close as possible to that ETA.",
 "cites": [
  {"key": "14 CFR 91.185", "path": "(c)(3)(i)", "spans": [{"text": "When the clearance limit is a fix from which an approach begins"}, {"text": "commence descent or descent and approach as close as possible to the expect-further-clearance time"}, {"text": "as close as possible to the estimated time of arrival"}]},
  {"key": "14 CFR 91.185", "path": "(c)(3)(ii)", "spans": [{"text": "leave the clearance limit at the expect-further-clearance time if one has been received"}, {"text": "upon arrival over the clearance limit, and proceed to a fix from which an approach begins"}, {"text": "as close as possible to the estimated time of arrival"}]}
 ]}
```

### P23

**`Q2`** (D-31)

```json
{"id": "Q2", "kind": "requirement",
 "label": "VOR check within 30 days for IFR",
 "summary": "To fly IFR using VORs, check the VOR equipment within the preceding 30 days unless it is maintained under an approved procedure. Allowed error: plus or minus 4 degrees with a test signal or ground checkpoint at the departure airport; if neither is available, 6 with an airborne checkpoint or, failing that, an airway check; 4 between two independent receivers.",
 "cites": [
  {"key": "14 CFR 91.171", "path": "(a)", "spans": [{"text": "under IFR using the VOR system of radio navigation"}]},
  {"key": "14 CFR 91.171", "path": "(a)(1)", "spans": [{"text": "Is maintained, checked, and inspected under an approved procedure;"}]},
  {"key": "14 CFR 91.171", "path": "(a)(2)", "spans": [{"text": "operationally checked within the preceding 30 days"}]},
  {"key": "14 CFR 91.171", "path": "(b)(1)", "spans": [{"text": "at the airport of intended departure"}, {"text": "plus or minus 4 degrees"}]},
  {"key": "14 CFR 91.171", "path": "(b)(2)", "spans": [{"text": "plus or minus 4 degrees"}]},
  {"key": "14 CFR 91.171", "path": "(b)(3)", "spans": [{"text": "If neither a test signal nor a designated checkpoint on the surface is available"}, {"text": "use an airborne checkpoint"}, {"text": "plus or minus 6 degrees"}]},
  {"key": "14 CFR 91.171", "path": "(b)(4)(iii)", "spans": [{"text": "the maximum permissible variation between the published radial and the indicated bearing is 6 degrees"}]},
  {"key": "14 CFR 91.171", "path": "(c)", "spans": [{"text": "units independent of each other except for the antenna"}, {"text": "The maximum permissible variation between the two indicated bearings is 4 degrees."}]},
  {"key": "14 CFR 91.171", "path": "(b)(4)", "spans": [{"text": "If no check signal or point is available, while in flight"}]}
 ]}
```

**`Q3`** (D-32)

```json
{"id": "Q3", "kind": "requirement",
 "label": "Log the VOR check: date, place, error, signature",
 "cites": [
  {"key": "14 CFR 91.171", "path": "(d)", "spans": [{"text": "enter the date, place, bearing error, and sign the aircraft log or other record"}, {"text": "if a test signal radiated by a repair station"}, {"text": "an entry must be made in the aircraft log or other record by the repair station"}]}
 ]}
```

**`Q4`** (D-33)

```json
{"id": "Q4", "kind": "requirement",
 "label": "Altimeter, static, altitude reporting: 24 calendar months",
 "summary": "IFR in controlled airspace needs the static system, altimeters and altitude reporting tested within 24 calendar months, and no flight above the altitude they were tested to.",
 "cites": [
  {"key": "14 CFR 91.411", "path": "(a)", "spans": [{"text": "No person may operate an airplane, or helicopter, in controlled airspace under IFR unless"}]},
  {"key": "14 CFR 91.411", "path": "(a)(1)", "spans": [{"text": "Within the preceding 24 calendar months, each static pressure system, each altimeter instrument"}]},
  {"key": "14 CFR 91.411", "path": "(d)", "spans": [{"text": "at an altitude above the maximum altitude at which all altimeters and the automatic altitude reporting system"}]},
  {"key": "14 CFR 91.411", "path": "(a)(2)", "spans": [{"text": "following any opening and closing of the static pressure system, that system has been tested and inspected"}]}
 ]}
```

### P25

**`K0`** (word limit only)

```json
{"id": "K0", "kind": "limit",
 "label": "PIC for compensation or hire, if qualified",
 "summary": "A commercial pilot may act as PIC for compensation or hire, including carrying persons or property, if qualified under the pilot rules and the rules for that kind of operation.",
 "cites": [
  {"key": "14 CFR 61.133", "path": "(a)(1)(i)", "spans": [{"text": "Carrying persons or property for compensation or hire"}, {"text": "the applicable parts of this chapter that apply to the operation"}]},
  {"key": "14 CFR 61.133", "path": "(a)(1)(ii)", "spans": [{"text": "For compensation or hire, provided the person is qualified"}]}
 ]}
```

**`K2`** (D-1)

```json
{"id": "K2", "kind": "limit",
 "label": "Second-class medical to use commercial privileges",
 "summary": "Exercising commercial privileges needs at least a second-class medical certificate, except in a glider (in a balloon, only for compensation or hire other than giving flight training).",
 "cites": [
  {"key": "14 CFR 61.23", "path": "(a)(2)", "spans": [{"text": "Must hold at least a second class medical certificate when exercising:"}]},
  {"key": "14 CFR 61.23", "path": "(a)(2)(ii)", "spans": [{"text": "Privileges of a commercial pilot certificate in an aircraft other than a balloon or glider"}]},
  {"key": "14 CFR 61.23", "path": "(a)(2)(iii)", "spans": [{"text": "Except as provided in paragraph (b)(5) of this section"}, {"text": "commercial pilot certificate with a balloon class rating for compensation or hire"}]},
  {"key": "14 CFR 61.23", "path": "(b)(5)", "spans": [{"text": "if the person is providing flight training"}]}
 ]}
```

**`K3`** (word limit only)

```json
{"id": "K3", "kind": "limit",
 "label": "Air carrier or commercial operator: operator certificate",
 "summary": "Operating as an air carrier or commercial operator also needs an operator certificate and operations specifications, and such operations may not be advertised or offered without FAA authorization.",
 "cites": [
  {"key": "14 CFR 119.5", "path": "(g)", "spans": [{"text": "may operate as a direct air carrier or as a commercial operator without"}, {"text": "an appropriate certificate and appropriate operations specifications"}]},
  {"key": "14 CFR 119.5", "path": "(k)", "spans": [{"text": "No person may advertise or otherwise offer to perform an operation subject to this part"}]}
 ]}
```

**`K5`** (D-34)

```json
{"id": "K5", "kind": "limit",
 "label": "Teaching flying needs a flight instructor certificate",
 "summary": "Giving solo training, endorsing applicants or endorsing logbooks for training given needs a flight instructor certificate; exceptions include lighter-than-air commercial pilots in those aircraft, ground instructors, and airline or training-center programs.",
 "cites": [
  {"key": "14 CFR 61.3", "path": "(d)(2)", "spans": [{"text": "no person other than the holder of a flight instructor certificate"}, {"text": "with the appropriate rating on that certificate"}]},
  {"key": "14 CFR 61.3", "path": "(d)(2)(i)", "spans": [{"text": "Give training required to qualify a person for solo flight and solo cross-country flight"}]},
  {"key": "14 CFR 61.3", "path": "(d)(3)(i)", "spans": [{"text": "commercial pilot certificate with a lighter-than-air rating"}]}
 ]}
```

**Note on `K2`** (D-35): "A commercial pilot can't use BasicMed to exercise commercial privileges, but can use it, if its conditions are met, when flying with private pilot privileges or instructing as pilot in command. Medical duration is in the medical pathway."
