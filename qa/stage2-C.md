# Stage 2 review C: P12, P14 and P33 at ed6b8ac

- **QA:** qa-engineer agent, 2026-12-28. **Content:** `ed6b8ac` on `wip/zero-to-hero`, compared with `main` `743087b`. **Pack:** 22 (hash matches its manifest), read-only.
- **Severity:** P0 = states wrong law. P1 = could lead someone to break a rule, or to believe they qualify when they don't. P2 = incomplete in a way that matters. P3 = wording, or a condition the card itself or a sibling chart already shows. Only P0 or P1 fails a chart.

## Result

| Chart | Decision at ed6b8ac | P2 | P3 |
|---|---|---|---|
| P12 v10 Which medical | **FAIL** (S-0, P1; corrected, was PASS) | S-1, S-5 | S-2, S-3 |
| P14 v8 VFR minimums | **PASS** | none | S-4 |
| P33 v7 Sport pilot and instructor | **PASS** | none | none |

**Correction, same day:** I first passed P12. That was wrong: I missed S-0, which reviewer E found through the same sentence in P07. Details are in the last section.

**Not fully independent.** I audited P33 last time and wrote its new M2 sentence (X-11 in `cross-E.md`), word for word. I also wrote part of P14's `WX4` note (X-12 to X-15). The changes in P12, the L3 note, and the make and model, 90-day and "safe reading" words in `WX4` are not mine. If sign-off needs a reader who wrote none of it, P33 M2 needs one.

## The two rulings

**P12 D3: the wider exception is right.** "Except in gliders and balloons" holds for every group the sentence names:

| Group | Rule |
|---|---|
| Student | 61.23(b)(1) |
| Private | (b)(3) glider, (b)(4) balloon |
| Instructing as PIC | (b)(6)(ii) glider; (b)(5) balloon, where commercial pilots give the training |
| Practical tests | (b)(10) |
| Recreational | No effect: 61.101(e)(2) bars recreational pilots from acting as PIC of gliders and balloons |

**Sport privileges at night: D4's note alone is not quite enough, but this is a P2, not a P1.** 61.329(b) and 61.23(c)(1)(vi) require a medical certificate or BasicMed at night even in a glider or balloon. D4's note says so for instructors only. A private pilot without a glider rating, flying a glider on sport privileges, reads D3 and sees "private" and "except in gliders". It isn't a P1 because D3 is about private privileges, the note on G says sport pilots have other rules, and the case is narrow. Fix: S-1.

**P12 D9b: the rule is right in the summary and highlight, but not in the label.** 61.23(c)(3)(iv) bars BasicMed only if the most recent application was completed and denied. The highlight now quotes that in full. The label still says "not after a denial". Fix: S-2 and S-3.

## Findings and proposed text

All replacement text here is mine, so **another reviewer must approve it**.

- **S-1 (P2). P12 D3.** Add this note, and add D4's 61.329(b) cite and highlight to D3:

> The glider and balloon exception doesn't cover acting as pilot in command at night with sport pilot privileges. That needs a medical certificate or BasicMed in any aircraft, including a glider or balloon, whatever certificate the pilot holds (14 CFR 61.329(b), 61.23(c)(1)(vi)).

- **S-2 (P3). P12 D9b label** is stricter than the rule: a pilot denied once and approved later is not barred. Replace "BasicMed: not after a denial, suspension or revocation" with:

> BasicMed: last medical or application can rule it out

- **S-3 (P3). P12 D9b summary.** In "or last special issuance withdrawn or application denied", "last" can be read as not covering the application. Same length:

> Not if the last medical was suspended or revoked, last special issuance withdrawn, or last application denied.

- **S-4 (P3). P14 WX4 note.** 61.87(o)(1) and (2) tie the student's night training to the airport of the solo flight and its vicinity. The endorsement is the gate, and P01, P09 and P10 show the rule. Replace "any other student needs night training and a night solo endorsement" with:

> any other student needs night training at the airport of the solo flight and in its vicinity, and a night solo endorsement

## Every change checked

| Change | Finding |
|---|---|
| P12 D3 summary and highlights | Correct; S-1 |
| P12 D4 note, 61.329(b) highlight | **Wrong, S-0.** The medical part and the highlight are right. The training and endorsement apply to any instructor with a sport pilot rating who trains at night, not only as PIC (61.415(n)). |
| P12 D9 | Correct. "Every 48" reads as 48 calendar months after "24 calendar months". No condition lost. |
| P12 D9b | Correct; S-2, S-3 |
| P12 D9c | Correct. "Complete special issuance first" keeps 68.9(a), and the physician's care clause keeps 61.23(c)(3)(i)(E). |
| P12 G note | Correct. "Aren't fully charted" is now accurate, since D3 and D4 chart part of it. |
| P14 WX4, student | Correct: 61.87(o)(3), make and model, training within the preceding 90 days; S-4 |
| P14 WX4, recreational | Correct. The words "flight or surface visibility" appear only as a quotation of 61.101(i)(3), followed by the safe reading. The 3-mile limits say "if either ... is below". |
| P33 M2 | Correct. 61.411 asks for 150 hours as a pilot, not all in airplanes; C4 has the breakdown. |
| P33 L3 note | Correct: 61.315(c)(12) bars flying if either visibility is below 3 miles, and (c)(13) requires visual reference to the surface. |

**Whole charts.** I read all three charts through, with each joined summary as one paragraph. Apart from S-0, nothing contradicts the changes, and P14 and P33 agree on sport visibility and night flying.

## Checks run

- Only the cards and notes listed in the task changed, plus version, authoring and `check` fields. No edges changed.
- The 19 sections I read for these changes have the same text in packs 21 and 22.
- Compiler against pack 22: 35 pathways, 2,071 highlights, 0 errors. My own check of the 251 highlights in these charts: all present; those that repeat name an occurrence.
- Gold rows for these charts: 18, no misses.
- With S-1 to S-4 applied to a scratch copy: 0 errors, P12's summary stays at 200 words, no gold misses.
- Not run: app build, Swift tests, simulator.

## Reviewer E's texts, and the corrected P12 verdict

Checked: Y-1 to Y-8 in `qa/stage2-E.md` (`94a2cbf`), against the whole of each section in pack 22. I wrote none of them.

### S-0 (P1). P12 D4 note: **P12 v10 FAILS at ed6b8ac**

D4's last sentence is the same as P07's. It ties the night training and endorsement to "an instructor acting as pilot in command". 61.415(n) bars an instructor with a sport pilot rating from training in an aircraft at night without them, whoever is pilot in command. D4 is the card about instructing while **not** pilot in command, so the reader it misleads is the one it is for. I had read 61.415(n) and still passed the sentence.

Replace D4's last sentence ("At night, however, ... endorsement.") with Y-1, word for word:

> At night, however, an instructor acting as pilot in command with sport pilot privileges needs a medical certificate or BasicMed in any aircraft, including a glider or balloon. Whether or not they act as pilot in command, instructors with a sport pilot rating may not give training at night until they have completed the night training and endorsement in 14 CFR 61.329 for that category and class (14 CFR 61.415(n)).

No other chart at `ed6b8ac` has the old sentence.

### Rulings on Y-1 to Y-8

| Text | Ruling | Reason |
|---|---|---|
| Y-1, P07 LP (and P12 D4) | **APPROVE** | Medical: 61.329(b), 61.23(c)(1)(vi), for the pilot in command in any aircraft. Training and endorsement: 61.415(n), for the category and class taught, whoever is pilot in command. By day, (c)(1)(iii) still allows a driver's license, as the note says. |
| Y-2, P11 P8 note | **CORRECT one word** | See below. The driver's license and logbook parts and the highlight match 61.23(c)(3)(i)(A) and 61.113(i)(3). |
| Y-3, P07 F0, F2, F6, I1, I3 | **APPROVE** | Match 61.56(b), (c)(1), (i) and 61.57(d)(2), (d)(3). |
| Y-3, P07 F5, I2 (no summary) | **APPROVE** | The labels and highlights keep the content. |
| Y-3, P07 F3 | **CORRECT** | See below. |
| Y-4, P11 P8 summary | **APPROVE** | 61.23(c)(3)(ii) to (iv): "last" is on all three. Same sense as S-3. |
| Y-5, P11 P1 | **CORRECT, for room only** | The text is right; one word goes to make room for P4. |
| Y-5, P11 P4 | **CORRECT** | See below. |
| Y-6, P09 S0 note | **APPROVE** | 61.89(c)(1) to (5), 61.94(a) and (b); 61.95(c) excludes both groups. |
| Y-7, P09 S1 highlight | **APPROVE** | Exact words of 61.89(a)(6). |
| Y-8, P09 S10 | **APPROVE** | 61.93(b)(1); the other conditions are highlighted on the card. |

### My corrections (another reviewer must approve these)

- **Y-2:** "helicopters" becomes "rotorcraft", the word in 61.113(i)(1). The last sentence reads:

> Transport category rotorcraft are excluded.

- **Y-3, F3:** this chart is for the instructor giving the review. Joined, "Instructors may skip the ground hour" can be read as that instructor skipping it for the pilot. 61.56(f) is only for a flight instructor who is being reviewed, and the published summary's "they" didn't have this problem. "Being reviewed" is added, and "through a" becomes "by" for room:

> Instructors being reviewed may skip the ground hour if, in that period, they met the instructor recent experience rules or reinstated by refresher course.

- **Y-5, P4:** the draft drops "government", so any "agency" would do. 61.113(e)(1) says "local, State, or Federal agency". "It" also pointed at the reimbursement, not the search:

> Search flights: fuel, oil, airport and rental reimbursement if sanctioned and directed by a government agency or search organization.

- **Y-5, P1:** "and carrying" becomes ", carrying", to stay at 200 words:

> Business flights: only if incidental to that business or job, carrying no passengers or property for hire.

### S-5 (P2). P12 leaves out the same BasicMed conditions as P11

E noted that P12 has no driver's license medical restrictions (61.23(c)(3)(i)(A)). It also lacks the transport category rotorcraft exclusion. P12 is the chart P11 sends readers to. Add this note to `D8`, and a cite to 61.23(c)(3)(i)(A) with the highlight `Comply with all medical requirements or restrictions associated with his or her U.S. driver's license`. This text is mine and needs approval:

> Follow every medical requirement or restriction on your driver's license (14 CFR 61.23(c)(3)(i)(A)). Transport category rotorcraft are excluded (14 CFR 61.113(i)(1)).

### Checks

- All of Y-1 to Y-8 with my corrections, plus S-0 to S-5, on one scratch copy of `ed6b8ac` against pack 22: 35 pathways, 0 errors. P07, P09, P11 and P12 are each at 200 words, the limit.
- Gold rows for P07, P09, P11, P12, P14 and P33: 36, no misses.
- P14 and P33 stay **PASS**.

## Final: P07, P09 and P11 at 4c954cc

Content: `4c954cc` on `wip/zero-to-hero`, pack 22, checked 2026-12-28.

| Chart | Decision at 4c954cc | P0 | P1 |
|---|---|---|---|
| P07 v7 Flight review and IPC | **PASS** | 0 | 0 |
| P09 v7 Student limits and solo | **PASS** | 0 | 0 |
| P11 v8 Private pilot privileges | **PASS** | 0 | 0 |

- **Changes since `ed6b8ac`:** only the cards listed for this check: P07 LP, F0, F2, F3, F5, F6, I1, I2, I3; P09 S0, S1, S10; P11 P1, P4, P8. The rest is version numbers, authoring lines and the notes files. Order and edges are the same.
- **Source of each text:** P07 F3 and P11 P1 and P4 are reviewer D's versions in `qa/stage2-D.md` (`e35562b`), not mine. Reviewer E approved them, and I agree. The other summaries match `qa/stage2-E.md` word for word. The LP and S0 notes and the S1 highlight match the copy I tested. The P8 note is E's text with "rotorcraft".
- **P07 F5 and I2 without summaries:** nothing becomes misleading. The joined paragraph no longer says that a review can be combined with other recency training, or that the IPC covers the ACS areas. Neither gap allows anything the rules forbid, and both labels and highlights still say it.
- **Read as compiled:** each full chart once, with its joined summary as one paragraph. No sentence allows something its section forbids.
- **Highlights:** 135 in these charts, all exact in pack 22, in active sections, and each found once in its paragraph.
- **Compiler:** 35 pathways, 2,075 highlights, 0 errors. Each of the three summaries is at the 200-word limit. The 36 gold rows for P07, P09, P11, P12, P14 and P33 have no misses.
- **Independence:** the only words of mine in these charts are "rotorcraft" in P11 P8, and "being reviewed" and "by refresher course" in P07 F3.
- **Not run:** app build, Swift tests, simulator. P12, P14 and P33 also changed in this commit and are not part of this check.

**For a later version (P3, not blocking):**

- P07 F6: joined, the simulator sentence doesn't say it is about the flight review, so it can seem to limit simulators for an IPC as well. That is stricter than the rule, and I3 gives the IPC rule.
- P09 S10: the summary doesn't say the 25 nm are measured from the airport where the student normally trains. The highlight does.

## Reviewer B's and D's texts for P04, P10, P18, P24, P26 and the endorsement list

Content: `4c954cc`, pack 22, checked 2026-12-28. Texts: `qa/z2h-stage2-B.md` (`3c00531`), `qa/z2h-stage2-A.md` (`959ced2`), `qa/stage2-D.md` (`5639db4`). I wrote none of them, and this section adds no wording of my own.

| Text | Ruling |
|---|---|
| B E-1, A E-9, D E-9: P04 `O1`, `O2` | **Tags go in.** One final version below (D's) |
| B E-2: P18 `C2` summary and two highlights | **APPROVE** |
| B E-4: P24 `R7` summary | **APPROVE** |
| B E-5: P26 edges `["S24/N6", "A"]`, `["S24/X4", "A"]` | **APPROVE** |
| B E-6: P10 `N3` `when` | **APPROVE** |
| D E-1: P10 `FS` summary (settles E-12) | **APPROVE** |
| D E-1: P10 `R0a` summary, with A's 61.23(c)(3)(i)(B) highlight | **APPROVE** |
| D E-2: A.7 note | Words **APPROVED**; `requiredByRule: false` **NOT approved** (P2) |
| D E-3: A.14 note | **APPROVE** |

B's E-3 and E-7 and A's E-10 (A.86) wait for a later version.

### P04 O1 and O2: the endorsement is required

- **61.183** opens with "To be eligible for a flight instructor certificate or rating", and (g) requires the logbook endorsement "appropriate to the flight instructor rating sought".
- **61.191(a)** makes an applicant for an added rating meet 61.183. **61.191(b)** waives only the fundamentals knowledge test.
- **61.187(a)** requires the same endorsement, for the areas of operation of the rating sought: (b)(2) for multiengine, (b)(7) for instrument.
- **61.39(a)(6)** applies to a practical test for a "certificate or rating".

So B is right, and leaving the tags off isn't the better choice. The untagged cards were incomplete (P2), not wrong, because they already send the reader to 61.183.

**Samples:** A.47 has a blank for category and class, so it fits multiengine (`O1`). A.48 is the instrument instructor sample (`O2`). The AC says each is needed in addition to A.1 and A.2, so D's version is complete and B's is not. All four cites are needed: the app shows the card's highlights as the rule behind each sample.

**Final, both cards.** Keep the current cites, label, `when` and `O1` summary. Add these after them:

```json
[
 {
  "key": "14 CFR 61.183",
  "path": "(g)",
  "spans": [
   {
    "text": "Receive a logbook endorsement from an authorized instructor on the areas of operation"
   }
  ]
 },
 {
  "key": "14 CFR 61.39",
  "path": "(a)(6)(i)",
  "spans": [
   {
    "text": "within 2 calendar months preceding the month of application"
   }
  ]
 },
 {
  "key": "14 CFR 61.39",
  "path": "(a)(6)(ii)",
  "spans": [
   {
    "text": "Is prepared for the required practical test"
   }
  ]
 },
 {
  "key": "14 CFR 61.39",
  "path": "(a)(6)(iii)",
  "spans": [
   {
    "text": "demonstrated satisfactory knowledge of the subject areas in which the applicant was deficient on the airman knowledge test"
   }
  ]
 }
]
```

- `O1`: `"endorsements": ["A.47", "A.1", "A.2"]`
- `O2`: `"endorsements": ["A.48", "A.1", "A.2"]`

**New entry in `endorsements.json`, between A.47 and A.49:**

```json
{
 "id": "A.48",
 "title": "Flight instructor certificate with instrument–(category/class) rating/practical test: 14 CFR §§ 61.183(g) and 61.187(a) and (b)(7)",
 "note": "The endorsement for a practical test is required in addition to the 14 CFR § 61.39 endorsements provided in endorsements 1 and 2 (see paragraphs A.1 and A.2).",
 "wording": "I certify that [First name, MI, Last name] has received the required certificated flight instructor - instrument training of 14 CFR § 61.187(b)(7). I have determined they are prepared for the certificated flight instructor - instrument–[airplane, helicopter, or powered-lift] practical test.",
 "page": "A-16",
 "requiredByRule": true
}
```

The title, note, wording and page were copied by `endorsements.py extract` from the PDF with the SHA-256 in `docs/ZERO-TO-HERO.md` 4.1, and `verify` finds no differences. I also read page A-16 as an image: nothing is cut, and the hyphens and dashes match. `requiredByRule` is `true` because of 61.183(g) and 61.187(a).

### Why the others are right

- **P18 `C2`:** Appendix C 4(b)(2) to (4) limit credit to a share of the "hour requirements of the course or of this section, whichever is less". The new summary says required hours, not hours flown.
- **P24 `R7`:** the card cites 61.129(a)(3)(v), "within the preceding 2 calendar months from the month of the test". 61.65(d)(2)(i) counts from the date of the test and 61.39(a)(6)(i) from the month of application, but this card cites neither. B says the highlight already shows the starting point. It doesn't: it stops at "2 calendar months". The opened paragraph does show it, and a longer highlight would pass the 60 percent limit.
- **P26 edges:** 61.49 applies to any failed test, and 61.31(i) to any tailwheel airplane. Only the "Commercial single-engine" start changes, by these two cards in each view.
- **P10 `N3`:** 61.93(b)(1) is about "another airport". 39 characters, limit 40.
- **P10 `FS`:** 61.87(a) puts the test, training and proficiency on all solo flight. 61.87(n) requires an endorsement by an instructor "who gave the training within the 90 days preceding the date of the flight", so the dating is exact, and "Every" is more accurate than "First". Lost: the word "specific" before make and model, which changes nothing. The 90-day update in 61.87(p)(4) stays on `L1`, and night solo, 61.87(o), on `N1`.
- **P10 `R0a`:** "At any point after July 14, 2006, have held a medical certificate" is 61.23(c)(3)(i)(B). "Conditions include" keeps it from reading as the full list, which `R0h` has.
- **A.14 note:** matches 49 CFR 1552.15(c)(2) and (c)(3), and the rule's printed text does differ from the sample. "Can" doesn't make the record look optional: the card highlights "must maintain records", and the AC's own note says "must keep".

### A.7: keep requiredByRule true

Read alone, D's note is safe: it says the update is required every 90 days and that each solo still needs the 61.87(n) endorsement. But with `requiredByRule: false`, the wording screen (`EndorsementScreen.swift` at `3cdc31b`) prints **"The rule doesn't require this endorsement."** above the sample, before the note. A student on day 91 could stop there. Under 61.87(p)(4) the solo endorsement stays current only if the logbook is updated, and A.7 is the FAA's sample for that update.

- **Now:** leave the A.7 entry as it is: `true`, no note. A calls that stricter than the rule, and it misleads nobody into flying.
- **Once the compiler and the app accept a note on a required endorsement:** add D's note word for word, still with `true`.

### Checks

All approved texts are on one scratch copy with the final `O1` and `O2` and the A.48 entry. A.7 is unchanged there, and the A.14 note was read but not compiled.

- **Compiler:** 35 pathways, 2,093 highlights, 0 errors. The 429 highlights in P04, P10, P18, P24 and P26 are exact and unique.
- **Words:** P10 stays at 200 in both full views. P26 goes from 200 to 191. P24 is at 173 in the Part 61 view and P18 at 122 in the Part 141 view.
- **Gold questions:** 36 rows for P01, P04, P10, P18, P24 and P26, no misses.
- **PDF, measured:** I built the app's own export code (`wip/stage2-app`, `3cdc31b`) as a command-line tool.

| P26 | Pages before | Pages after |
|---|---|---|
| Full route, Part 61 (cap 9) | 9 | 9, quotes at 88 percent size (94 before) |
| Full route, Part 141 (cap 9) | 9 | 9, quotes at 82 percent size, as before |
| Every other start | 4 to 7 | the same |

The full Part 141 route is at the smallest quote size, so the next step would drop the AI summary. Before and after these edits, the P26 starts "Student pilot" and "Private" print over their 4-page cap, and "Student pilot", "Private" and "Private + IR" leave out the AI summary and the "Only if" quotes. P04, P10, P18 and P24 keep the same page counts.

**Not run:** the app itself, Swift tests, the simulator. The PDF tool runs on macOS, so page breaks on an iPhone could differ slightly.
