# QA z2h stage 2, reviewer A: P10, P04 and the endorsement list

- **QA:** qa-engineer agent, reviewer A. Reviewer B had P10 and P04 last time. Some text on P10 is mine from earlier rounds (K0, R1c, B5, R1f).
- **Date:** 2026-12-28. **Content:** `ed6b8ac` (`wip/zero-to-hero`). **Main:** `743087b`. **Pack:** live pack 22, downloaded and checked against its signature.
- **FAA document:** AC 61-65K, SHA-256 `34c255d17ffa65c4a2454343c9ab8dfc2a9069e782ecb72a8d53d287e290b2c9`, the hash the list names.
- **Severity:** as in `qa/z2h-review-A.md`. Only a P0 or P1 fails a chart.

## Result

| What | Content commit | Decision |
|---|---|---|
| **P10 v11** | `ed6b8ac` | **PASS** |
| **P04 v9** | `ed6b8ac` | **PASS** |
| **Endorsement list**, 33 entries | `ed6b8ac` | **PASS** |

No P0 or P1. Seven P2 and five P3 are below. **All replacement text here is mine, so another reviewer must approve it.**

## Mechanics

| Check | Result |
|---|---|
| Highlights in P10 and P04 against pack 22 | 245, each exactly once in its paragraph |
| The 32 sections they cite | Same text in pack 21 and pack 22. Parts 61, 91, 141 and 49 CFR 1552 match the eCFR of 12/22/2026; Part 68 was compared earlier today. Tables not compared |
| Compiler, all 35 pathways, on pack 22 | 0 errors |
| Joined summary, from "Nothing" | P10: 200 words in both views. P04: 177 (Part 61), 200 (Part 141) |
| "Flight or surface visibility" | Not in P10 or P04. P10 L2 highlights only the 3 and 5 statute miles |

I read all 47 P10 cards and 26 P04 cards against the whole cited sections, and each joined summary as one paragraph.

## Corrections on main

**All still exist.** P04 has every highlight and correction from main. P10 moved some to new cards:

| Correction on main | Now on |
|---|---|
| R0a: who can't use BasicMed, special issuance first, physician's care | R0h, highlights and note |
| R0a: medical held after July 14, 2006 | R0h, and R0a's note. Not in the joined summary: E-1 |
| R0b: logged training, proficiency | R0p, and the First solo summary |
| R0c: logbook update every 90 days | L1. Not in the joined summary |
| R0d: planning endorsement | R0e, and the cross-country summary |
| R1g: 61.39(a)(6) items | R1k |
| Traffic pattern landings, medical for the checkride, AC 61-65K note | Unchanged, same cards |

## Endorsements

### Numbers, titles and wording

- **All 33 are exact:** number, title, wording, FAA note and page. I compared them with my own script and a different PDF text extractor from the author's, then read all 33 in the extracted text.
- The "must include" sentence is exact, on page A-7.
- **Every tag on P10 and P04 is on the right card.** Every `when` matches its rule.

### Required by the rule?

32 of the 33 answers are right. The exception is A.7.

| Endorsement | Ruling |
|---|---|
| **A.3** | **Not required: right.** 61.87(b) asks for a knowledge test, given and reviewed by the instructor. The note is right |
| **A.4** | **Not required: right.** The note drops "logged": E-6 |
| **A.7** | **"Required" is wrong as worded.** 61.87(p)(4) requires an authorized instructor to update the logbook every 90 days and doesn't call that an endorsement: E-2 |
| **A.14** | **Not required: right,** 1552.15(c)(2) says "may". The note leaves out that the rule sets its own wording: E-3 |
| **A.44** | **Required: right,** through 61.39(a)(6). But its 2 calendar months run back from the test, and the rule's from the month of application: E-4 |
| **A.46** | **Not required: right.** 61.183(f) asks only for a test, 61.35(a)(1) needs an endorsement only "if required by this part", and AC 9.2 says instructor applicants needn't show evidence of training for it, except on a retest |
| **A.2** | Required only after missed questions. The FAA's title says "as required" and the cards say "missed topics", so this is clear enough |
| **A.72 to A.75** | Required, apart from the older-experience exceptions in 61.31(e)(2), (f)(2), (g)(3) and (i)(2) |
| The other 22 | Required: right. Each rule names an endorsement |

**The signature line:** correct to show, as the AC's own words. It is FAA guidance, and "as applicable" matters because a ground instructor has no end date. The app introduces it with "The AC says", which is right.

### O1 and O2 without a tag

**Leaving the tags off is acceptable, but the reason given isn't right.** 61.191(a) sends the applicant to all of 61.183, and both cards already cite 61.183. A new instructor rating does need the 61.183(g) endorsement and the 61.39 one. See E-9.

## Findings

### P2

**E-1. P10 R0a: the joined summary offers BasicMed without the condition that stops most new students.** A bare "unless using BasicMed" isn't the P1 found on live P10, because it doesn't pose as a full list, and R0h says "all its conditions, not just a license". Main's summary does state the condition, so this one should too. These six edits go in together and keep 200 words in both views:
- R0a: `Solo and private flying need at least third class, unless using BasicMed, which requires an FAA medical held after July 14, 2006.`
- R0a, add 61.23(c)(3)(i)(B): `At any point after July 14, 2006, have held a medical certificate`
- T0: `Before flight training, the provider must establish you are a U.S. citizen, U.S. national, DoD endorsee, or candidate with a valid TSA Determination of Eligibility.`
- M0: `Student pilot certificate: at least 16, able to read, speak, write and understand English.`
- FS: `First solo: only after instructor's knowledge test, logged pre-solo training, proficiency judged by an authorized instructor, and a make-and-model solo endorsement from an instructor who gave the training within 90 days before the flight.`
- XC: `Solo cross-country: ground and flight training, category and make-and-model endorsements, and planning endorsement for each flight, with limited exceptions.`
- R1b: `Knowledge test: endorsement first; pass counts 24 calendar months.`

The extra highlight may affect the 4-page PDF. I couldn't measure that.

**E-2. A.7: "The rule requires this endorsement" overstates 61.87(p)(4).** It is stricter than the rule, so nobody is misled into flying.
- `requiredByRule`: `false`
- `ruleNote`: `This rule requires an authorized instructor to update the logbook every 90 days. It doesn't call the update an endorsement.`

**E-3. A.14: the note doesn't say the rule has its own wording, for both logbooks.** 1552.15(c)(2) prints the text to use. The AC's sample differs slightly, and the AC allows an "other record" in place of the instructor's logbook.
- `ruleNote`: `This rule lets the provider record the check with this endorsement in both logbooks, using the rule's own wording, or keep copies of the documents instead.`

**E-4, E-5, E-7, E-8. Four FAA samples don't match everything their rule asks for.** The FAA's text must stay word for word, so the gap needs a line of ours. In each case the card's highlight already shows the rule.

| # | Sample, card | Text to add |
|---|---|---|
| E-4 | A.44, P18 R6e | `FAA sample A.44 counts the 2 calendar months back from the date of the test. This rule counts them back from the month of application.` |
| E-5 | A.5, P10 N1 | `FAA sample A.5 has no blank for the make and model. This rule requires the night solo endorsement to be for the specific make and model.` |
| E-7 | A.10, P10 R0e | `FAA sample A.10 leaves out two statements this rule requires: that the student is prepared to make the flight safely under the known conditions, and that any limitations required by the student's authorized instructor are met.` |
| E-8 | A.78, P26 A | `FAA sample A.78 says the applicant is prepared for the practical test. This rule requires the endorsement to say the person was found competent in the aeronautical knowledge areas and proficient in the areas of operation.` |

- **Works today:** add each as a note on its card, with copies in P26 on `S18/R6e`, `S10/N1` and `S10/R0e`. For A.78, add it to the end of A's note.
- **Better:** allow `ruleNote` on required endorsements too and show it on the wording screen, next to the sample. That needs a small change in the compiler and in the app.

### P3

**E-6. A.4: the note drops "logged".**
- `ruleNote`: `This rule asks for logged training and the instructor's judgment, not a separate endorsement.`

**E-9. P04 O1 and O2: add the endorsements for the new rating.** Both cards need these cites:
- 61.183(g): `Receive a logbook endorsement from an authorized instructor on the areas of operation`
- 61.39(a)(6)(i): `within 2 calendar months preceding the month of application`
- 61.39(a)(6)(ii): `Is prepared for the required practical test`
- Tags: O1 `A.47`, `A.1`. O2 `A.48`, `A.1`. A.48 (page A-16) isn't in the list yet.

**E-10. P10 R1b: a home-study student has a different sample.** 61.103(d)(1) allows a reviewed home study, and the AC has A.86 for that (page A-23). A.36 says the person "has received the required training".
- Add A.86 to the list and to R1b. The same applies to P18 R2 and P24 R3.
- The PDF extractor would cut "I certify" from A.86, because it looks for "I have reviewed". Check that text by hand.

**E-11. P04 has no English language condition,** 61.183(b). A commercial or ATP holder has already met it. There is no room in the Part 141 summary, so add only the highlight on M0:
- 61.183(b): `Be able to read, speak, write, and understand the English language`

**E-12. P10's joined summary doesn't mention the 90-day logbook update.** Main's does. Card L1 states it in its label, so nothing is lost from the chart, and there is no room for it beside E-1. No change proposed.

## Tests of the replacement text

On a copy of `ed6b8ac` with pack 22, the chart text in E-1, the notes in E-4, E-5, E-7 and E-8, and E-9 to E-11 compile together with 0 errors. The list changes in E-2, E-3 and E-6 are valid. No summary is over 200 words.

## Not verified

- **The app and its PDFs.** I read the app's text for endorsements but didn't run it. PDF length isn't measured.
- **The PDF pages as images.** The tool to render them isn't installed, so symbols were checked in extracted text only.
- **Tag placement on P18, P24 and P26.** That is reviewer B's.
- **A flight instructor's review.** This compares text with the rules and the AC only.

---

# Sign-off read: P18 v11, P24 v11 and P26 v12 at `edfcafe`

- **Content:** `edfcafe` on `wip/zero-to-hero` (its head), against `ed6b8ac`. **Pack:** live pack 22, read-only. **Date:** 2026-12-28.
- No pathway, list or `check` block was edited. No build or simulator was run.

| Chart | Result | P0 | P1 |
|---|---|---|---|
| **P18 v11**, Part 61 and Part 141 | **PASS** | 0 | 0 |
| **P24 v11**, Part 61 and Part 141 | **PASS** | 0 | 0 |
| **P26 v12**, as compiled, Part 61 and Part 141, all six starts | **PASS** | 0 | 0 |

## Only the approved texts changed

Each changed text matches a review report word for word. No card was added, removed or moved. Labels and notes are the same.

| Changed | Text from | Approved by |
|---|---|---|
| P18 `C2` summary and two highlights | B, E-2 | C |
| P24 `R7` summary | B, E-4 | C |
| P26 edges `S24/N6` and `S24/X4` to `A` | B, E-5 | C |
| Borrowed from P10: `T0`, `M0`, `XC`, `R1b` summaries | **A (mine), E-1** | D |
| Borrowed from P10: `FS`, `R0a` summaries | D's corrections of my E-1 | C |
| Borrowed from P10: `R0a` highlight | **A (mine), E-1** | D, C |
| Borrowed from P10: `N3` `when` | B, E-6 | C |
| Borrowed from P04: `M0` highlight | **A (mine), E-11** | D |
| Borrowed from P04: `O1`, `O2` cites and tags | C's final version, from **mine (E-9)**, B's and D's | C |

The approvals are in `qa/stage2-C.md` (`a6d320f`) and `qa/stage2-D.md` (`5639db4`). I don't sign my own wording here; I only confirm that it reads correctly in P26. B signs P10, P04 and the endorsement list.

## The two new cards for "Commercial single-engine"

Both are right.

- **`N6`, "Failed a test"**, A.77: the step has a practical test, and 61.49 applies to any failed knowledge or practical test.
- **`X4`, "PIC of a tailwheel airplane"**, A.75: 61.31(i) covers any tailwheel airplane, single-engine or multiengine.
- Both show as "only if" cards, so neither looks compulsory.
- This start goes from 36 to 38 cards in the Part 61 view and from 40 to 42 in the Part 141 view. The other five starts and the full route have the same cards in the same steps. There, both cards stay in the commercial step, and neither is repeated in the multiengine step.

| Start | Part 61 cards | Part 141 cards |
|---|---|---|
| Nothing | 104 | 106 |
| Student pilot | 95 | 97 |
| Private | 66 | 67 |
| Private + IR | 55 | 57 |
| Commercial single-engine | **38** | **42** |
| Commercial SEL + MEL | 30 | 32 |

## The full read

- **P18 `C2`:** right. Appendix C 4(b)(2), (3) and (4) each take a share of the required hours "of the course or of this section, whichever is less".
- **P24 `R7`:** right. 61.129(a)(3)(v) counts "from the month of the test".
- **P26 joined summary:** 191 words in both views. Read as one paragraph, it states no rule wrongly and drops no condition that would make something look allowed.
- **"Every solo: only after ..."** under the "First solo" step reads correctly: 61.87(a) and (n) apply to every solo flight.
- **`R0a`** shows on its card in P26, not in the joined summary. "Conditions include" doesn't read as a full list, and `R0h` follows it.
- **`O1` and `O2`** now show the endorsements an added instructor rating needs: 61.191(a), 61.183(g), 61.39(a)(6).
- P18's summary is 108 words (Part 61) and 122 (Part 141). P24's is 173 and 157.

## Checks

- **Compiler:** 35 pathways, 2,095 highlights, 0 errors.
- **Highlights:** 42 in P18, 87 in P24, 46 in P26, and 255 in the P10 and P04 cards it borrows. Each is exact and found once in its paragraph.
- **eCFR of 2026-12-22:** the text of every section cited in P18, P24 and P26 matches, tables excluded.
- **Tags and `when` in compiled P26:** the same as in the source charts on all 129 cards. Each tag's card cites the rule behind it, and every optional card has a `when` that states the real condition.
- "Flight or surface visibility" appears in none of the five charts.

## For a later version (not blocking, no wording proposed)

- **P2, P26 `S10/R0h`:** the driver's license medical restrictions, 61.23(c)(3)(i)(A), aren't on the BasicMed card. B found this on P10, and P26 borrows the card.
- **P3, P26 `A3` and `S04/O1`:** A.2 is about subjects missed on a knowledge test. The multiengine add-on often has no knowledge test (61.63(c)(4)), and then there is nothing for A.2 to cover. The cards don't say so. This is stricter than the rule, not looser.
- **P3, P18 `R5`:** the summary says "within 2 calendar months of the test". The rule says before the date of the test.
- **P3, P26 `S10/R1f` and `S10/B3`:** they don't say what the 2 calendar months and the 60 days are counted from. B found this on P10.
- **Still open from B's report:** E-3 (P18 `R6`, 61.65(a)(5)) and E-7 (A.86 for home study).

## Not verified

- **The app.** The steps and card counts come from my copy of its layout logic. The rule notes on required endorsements (A.5, A.10, A.44 and A.78 in P26) need the app version that shows them.
- **PDF length.** I didn't measure it. C measured the approved texts on a scratch copy, not `edfcafe` itself: the full route stays at 9 pages, its cap, in both views. C also found that the "Student pilot" and "Private" starts print over their 4-page cap, both before and after these edits.
- **A flight instructor's review.** This compares text with the rules only.
