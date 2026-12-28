# Cross-check D: corrected P12, P14 to P17, P19 to P23 and P25

- **Checked:** commit `a1619af` on `wip/live-corrections-audit`, against base `8136c4e`.
- **Findings being corrected:** `qa/audit-D.md` (D-1 to D-35).
- **Regulation text:** pack 21, opened read-only.
- **Checker:** wrote none of this text and didn't audit these charts before.

A PASS covers this commit only. FAIL is only for a P0 or P1.

## Verdicts

| Pathway at `a1619af` | Verdict | P1 | P2 | P3 |
|---|---|---|---|---|
| P12 v7 Medical | **PASS** | 0 | 1 (X-1) | 2 (X-4, X-5) |
| P14 v4 VFR minimums, airspace | **PASS** | 0 | 2 (X-2, X-3) | 0 |
| P15 v4 Airworthiness | **PASS** | 0 | 0 | 0 |
| P16 v5 Preflight, fuel, alcohol | **PASS** | 0 | 0 | 0 |
| P17 v5 NTSB reporting | **PASS** | 0 | 0 | 2 (X-6, X-7) |
| P19 v7 Instrument currency | **PASS** | 0 | 0 | 0 |
| P20 v4 IFR fuel, alternate | **PASS** | 0 | 0 | 0 |
| P21 v4 IFR minimums | **PASS** | 0 | 0 | 0 |
| P22 v3 Lost communications | **PASS** | 0 | 0 | 0 |
| P23 v4 IFR equipment | **PASS** | 0 | 0 | 0 |
| P25 v3 Commercial privileges | **PASS** | 0 | 0 | 0 |

No P0 or P1. All three original P1s (D-1, D-2, D-3) and all six original P2s (D-4 to D-8, D-11) are fixed. The P3s are fixed too, some only in a highlight or note. The three P2s below are all in notes on the two new cards; fix them before sign-off if the charts are being edited again.

## P2

**X-1. P12 `D9c` note: the specialist bar is looser than 68.9(c)(1) and (d)(1).** The note rules BasicMed out "if a specialist finds it makes flying unsafe". The rule also rules it out if the specialist judges that the condition "may reasonably be expected to" make the pilot unable to fly. These bars apply to any clinically diagnosed mental health or neurological condition, but the sentence follows the special issuance list and can be read as covering only that list. The note also doesn't say that an "established medical history" counts, although the highlights do. This is P2 and not P1 because a specialist's warning of that kind would normally be read as adverse, and `D11` still applies. It is the closest call in this check, because no highlight on the card shows the missing words.

Replace the note's last sentence ("A mental health or neurological condition also rules BasicMed out ... caring for you.") with:

> A medical history of a listed mental health or neurological condition counts, not only a current diagnosis. Any diagnosed mental health or neurological condition, listed or not, also rules BasicMed out if your State-licensed medical specialist judges that it makes you unable to fly safely or may reasonably be expected to, or if your driver's license is revoked because of it; otherwise you certify every 2 years that you are under such a specialist's care for it.

**X-2. P14 `WX4` note: the night limits leave out two groups.**
- The card gives "student at night: 5". A student seeking a sport pilot certificate may not act as PIC at night at all (61.89(c)(2)).
- "Recreational pilots generally may not" doesn't give the exception's own minimum. Supervised solo at night needs 5 statute miles (61.101(i)(3)), and the card shows only 3 for recreational pilots.
- A sport pilot needs night training and a medical certificate or BasicMed as well as the endorsement (61.329(a) to (c)).

**X-3. P14 `WX4` note: pilots flying as sport pilots on a driver's license aren't mentioned.** A private pilot flying a sport-eligible aircraft on only a driver's license must follow the 61.315 limits (61.303(a) table, row (2)(ii)), including 3 miles. The card names only "sport" pilots, so that pilot could take the 1-mile Class G minimum.

**Superseded:** this replacement was incomplete. Use the text under X-8 and X-9 in the Final section.

One replacement fixes X-2 and X-3. Replace the note's last sentence ("Night flying has its own limits: ... night endorsement.") with:

> A pilot with a higher certificate who flies with sport pilot privileges on a driver's license alone follows the sport pilot limit. Night flying as pilot in command has its own limits: a student seeking a sport pilot certificate may not; a recreational pilot may not, except solo under an instructor's supervision toward another certificate or rating, with at least 5 statute miles; and a sport pilot needs the night training and endorsement, and a medical certificate or BasicMed.

## P3

| No. | Card | Problem | Replacement |
|---|---|---|---|
| X-4 | P12 `D9c` summary | 61.23(c)(3)(i)(E) applies to a diagnosed condition; the summary says "any condition" (stricter; the highlight is right) | "With certain mental health, neurological or heart conditions, complete the special issuance process first; be under a physician's care for any diagnosed condition that may affect flying." |
| X-5 | P12 `D6` summary | Read joined, `D5` is tied to an operation and `D6` isn't, so 12 months looks like the limit for private flying too (stricter; `D6b`'s label is right) | "Second-class jobs: 12 calendar months." |
| X-6 | P17 `K2` summary | "Fatally injured" is narrower than "suffers death" (830.2); the label and highlight are right | "An accident: between boarding for flight and disembarking, someone dies or is seriously injured (for example hospitalized over 48 hours, starting within 7 days, or a fracture, except simple ones of fingers, toes or nose), or the aircraft is substantially damaged." |
| X-7 | P17 `K7` summary | Only photographs are mentioned; 830.10(c) also requires sketches and notes (the highlight has all three) | "Preserve wreckage, cargo and records; move them only as needed to free injured or trapped people or protect wreckage or public, after sketches, notes and photos if possible." |

## Points checked closely

| Card | Result |
|---|---|
| P12 `D9c` conditions | All eleven conditions in 68.9(a)(1) to (3) are in the note, with the 2-year limit on substance dependence only and "once per diagnosis" on heart conditions only. The license bar and 2-year certification match (c) and (d). Bars: X-1 |
| P12 `D2`, P25 `K2` | Match 61.23(a)(2)(ii), (iii) and (b)(5): gliders exempt, balloons second class for hire except flight training. Airships aren't exempted |
| P12 `D3` | "Unless on BasicMed" is right for every operation listed; (a)(3)(i) to (iii) each carry that exception |
| P12 `D4` | Label, summary and note match 61.23(b)(7), (b)(8), (a)(3)(ii) and 91.109(c)(1) |
| P12 `D5`, `D5b`, `D6b` | Match every row of the 61.23(d) table. Balloon flight training is excepted in the highlight. Read joined without `D5b` and `D6b`, the periods are stricter, never looser |
| P14 `WX4` numbers | Match 61.89(a)(6), 61.101(e)(9) and 61.315(c)(12), and are correctly limited to acting as PIC. Who they apply to: X-2, X-3 |
| P14 `WE`, `WC` | Class C, D and E below 10,000 feet share the same numbers, so the joined sentence is right. "Below 10,000 feet" applies only to Class E. `WC` keeps its label and highlights |
| P14 `WG1`, `WX3` | The dropped words don't change the meaning; "unless" still applies only to the sunrise-to-sunset limit |
| P14 `NE` note | Matches 91.126(d) and 91.127(c) |
| P15 `A2`, `A6` | "Registration" also fits the other documents 91.203(a)(2) accepts. "Preceding" is still in the `A6` highlight |
| P15 `A4m`, `A4n` | Match 91.213(a)(4), (d)(3) and (d)(4) |
| P16 `F7`, `F8` | The patient exception now goes only with drugs; drug results added from 91.17(d) |
| P23 `Q2` | Order of methods and the 4, 6 and 4 degree limits match 91.171(b) and (c) |
| P25 `K0`, `K3` | Nothing lost in the shorter text. "Also needs" still says the pilot certificate isn't enough |

## How it was checked

- Every changed label, summary, note, citation and highlight was compared with its whole section or, for long sections, the whole lettered paragraph, plus related paragraphs such as 61.303 and 61.329. Each summary was also read as the app joins it.
- `a1619af` compiles with 0 errors (35 pathways, 1708 highlights). In these 11 charts, 427 highlights were checked for exact, unique text: 0 bad.
- With all the replacements above applied to a scratch copy, it still compiles with 0 errors. P12, P14 and P17 are then at the 200-word limit, so any further summary text needs a cut.
- **Not checked:** the AC 120-12A wording in P25's `K3` note (the download didn't return the document; the author's notes say it was read on faa.gov), the pack against the current eCFR, and the app's display of these charts.

## Final

**Sign-off result at `3d1888a`** on `wip/live-corrections-audit`. This replaces every earlier verdict in this file.

| Pathway | At `3d1888a` | Since `50fa317` |
|---|---|---|
| P12 v9 | **PASS** | `D4` note and two highlights changed |
| P14 v7 | **PASS** | `WX4` note changed (`9dd290b`) |
| P15 v4 | **PASS** | unchanged |
| P16 v5 | **PASS** | unchanged |
| P17 v6 | **PASS** | unchanged |
| P19 v7 | **PASS** | unchanged |
| P20 v4 | **PASS** | unchanged |
| P21 v4 | **PASS** | unchanged |
| P22 v3 | **PASS** | unchanged |
| P23 v4 | **PASS** | unchanged |
| P25 v3 | **PASS** | unchanged |

`3d1888a` compiles with 0 errors; 429 highlights in these 11 charts, 0 bad. In P12 and P14, the only other changes are the version, the authoring line and the notes files.

### P14 `WX4`

The note at `3d1888a` matches `qa/cross-E.md` (`248d405`) word for word. The independent read is under "P14 after the new `WX4` note" below: no sentence allows something the rules forbid.

### P12 `D4`

| Sentence in the note | Result |
|---|---|
| Instructor as PIC "except in a glider or balloon, needs a medical certificate or BasicMed" | Matches 61.23(a)(3)(ii), (b)(5) and (b)(6). The driver's license option for sport instructors comes three sentences later |
| Safety pilot is required crew | Matches 91.109(c)(1) and 61.23(b)(7). Read alone it is too strict for gliders; the next sentence corrects that |
| "No medical is needed to instruct in a glider or balloon" | Matches (b)(5) for commercial balloon pilots and (b)(6)(i) and (ii) for instructors with a sport or glider rating. The last sentence gives the night exception |
| Sport instructor "may be able to use a U.S. driver's license instead" | Matches (c)(1)(iii). "May be able" and the pointer to 61.23(c) cover its conditions |
| At night with sport pilot privileges: medical or BasicMed "in any aircraft, including a glider or balloon" | Right for a pilot in command: 61.329(b), and 61.23(c)(1)(vi), which overrides (b)(2) and (b)(6). 61.415(n) itself names only the night experience and endorsement. For an instructor who isn't PIC or required crew, (b)(7) still applies, so the sentence is stricter than the rule there |

Both new highlights are the right paragraphs. The label and summary are unchanged and correct. Nothing on the card lets an instructor fly without a medical that the rules require.

**`D3` can wait.** "Instructing as PIC" under third class has no glider or balloon exception. A glider or balloon instructor who reads only `D3` or the joined summary could think a medical is needed when it isn't. It can't lead anyone to fly without a required one, and the notes on `D4` and `G` point to the exception.

**For a later version (P3, none blocks):**
- **X-18, `D3` summary:** "instructing as PIC (except in gliders and balloons)". This needs a cut elsewhere, because P12 is at 200 words.
- **X-19, `D4` note, last sentence:** "At night, however, an instructor acting as pilot in command with sport pilot privileges needs a medical certificate or BasicMed in any aircraft, including a glider or balloon, as well as the night training and endorsement." This limits it to PIC and adds what 61.415(n) requires. P07 `LP` has the same sentence.
- **X-20, `D4` highlights:** add 61.329(b) for the night sentence, which has no highlight.
- **X-21, `G` note:** it says glider and balloon rules "aren't charted here", but `D2` and `D4` now chart part of them. Use "aren't fully charted here".

### Earlier check at `50fa317`

**Check of `50fa317`** on `wip/live-corrections-audit`, compared with `a1619af`.

| Pathway | At `50fa317` |
|---|---|
| P12 v8 | **PASS** |
| P14 v5 | **FAIL** (X-8, X-9), fixed since |
| **P14 v7 at `9dd290b`** | **PASS** |
| P15 v4 | **PASS** (unchanged) |
| P16 v5 | **PASS** (unchanged) |
| P17 v6 | **PASS** |
| P19 v7 | **PASS** (unchanged) |
| P20 v4 | **PASS** (unchanged) |
| P21 v4 | **PASS** (unchanged) |
| P22 v3 | **PASS** (unchanged) |
| P23 v4 | **PASS** (unchanged) |
| P25 v3 | **PASS** (unchanged) |

### P14 `WX4` note: two P1s

Both are in the last two sentences, which were applied exactly as this report proposed. The first error is in this check's own wording. The second was already in the note at `a1619af` and was missed here.

- **X-8. The sport limits are tied to the driver's license only.** The note says a pilot with a higher certificate follows them when flying "on a driver's license alone". The table in 61.303(a), row (1)(iii), also applies the 61.315 limits to a pilot who has a medical certificate but flies a category or class on a sport pilot endorsement, without a rating for it. That pilot could take the note to mean that the medical lifts the 3-mile limit, and use 1 mile in Class G.
- **X-9. The recreational pilot limit starts at sunset, not at night.** 61.101(e)(6) and (i)(3) say "between sunset and sunrise". This chart's own note on `W` defines night as starting at the end of evening civil twilight, so a recreational pilot could believe that flying just after sunset is allowed.

**Superseded:** use the full note in `qa/cross-E.md` at `248d405` instead.

Replace everything in the `WX4` note from "A pilot with a higher certificate" to the end with:

> A pilot with a recreational certificate or higher follows the sport pilot limits in this note too when relying on a driver's license alone (no medical certificate or BasicMed), or when flying on a sport pilot endorsement instead of a category and class rating. Night flying as pilot in command has its own limits: a student seeking a sport pilot certificate may not; a recreational pilot may not between sunset and sunrise, except solo under an instructor's supervision toward another certificate or rating, with at least 5 statute miles flight or surface visibility; and a sport pilot needs the night training and endorsement, and a medical certificate or BasicMed.

With this text in a scratch copy of `50fa317`, all 35 pathways compile with 0 errors. It is a note, so the summary word count doesn't change. After it is applied, P14 needs only a check of that one note.

### What was checked

- **Changes:** in P12, P14 and P17 the only text changes are the ones this report asked for, word for word. The rest is version numbers, authoring history and the matching entries in `pathways/notes`. No label, citation, highlight, edge or `check` block changed.
- **Unchanged charts:** P15, P16, P19 to P23 and P25 have no differences in their pathway or notes files.
- **P12 `D9c` note:** matches 68.9(a), (c) and (d). It is long but clear: the listed conditions first, then the bars for any diagnosed condition, "listed or not".
- **P12 and P17 joined summaries:** read correctly. P17 `K7` is terse, but it keeps "only as needed" and "if possible".
- **P14 joined summary:** correct. The problems are only in the note.
- **Compile:** `50fa317` has 0 errors; 427 highlights in these 11 charts, 0 bad.

### P14 after the new `WX4` note

**P14 v7 at `9dd290b`: PASS.** Its `WX4` note matches the reviewed text word for word. Since `78b6d73`, nothing else in P14 changed except the version, the authoring line and the P14 notes file. It compiles with 0 errors. The version before it, v6 at `78b6d73`, was a **FAIL** on X-12.

**P12 has changed since its PASS.** The PASS above is for v8 at `50fa317`. `3d1888a` makes it v9, with a new `D4` note and highlights, which this check has not reviewed.

The text checked is the whole note in the "P14 WX4" section of `qa/cross-E.md` at `248d405`. X-12 was right, and this check missed it: "3 statute miles flight or surface visibility" can be read as either one being enough. The rules bar the flight when either is below 3.

| Sentence in the new note | Result |
|---|---|
| "on top of the airspace minimums; the higher one governs" | Right. It also stops a student, sport or recreational pilot from using the 1 mile on the Class G and special VFR cards |
| "if either the flight visibility or the surface visibility is below" 3, or 5 for a student at night | Matches 61.89(a)(6), 61.101(e)(9) and 61.315(c)(12). It can't be read as either being enough |
| Visual reference to the surface | Matches 61.89(a)(7), 61.101(e)(10) and 61.315(c)(13) |
| Who else follows the sport limits | Matches the 61.303(a) table. "With sport pilot privileges" also covers privileges gained by practical test under 61.321(b) |
| Student at night | 61.89(c)(2) bars a student seeking a sport certificate; 61.87(o) requires training and an endorsement for the others |
| Recreational pilot, sunset to sunrise | Matches 61.101(e)(6), (i) and (j) |
| Sport pilot at night | Matches 61.315(c)(5) and 61.329(a) to (c) |

The label and summary give the right numbers without saying which visibility counts. The highlights and note do. 61.89(b) concerns required crew, not visibility, so its absence is fine.

**Other P14 cards:** none has the "either is enough" problem. `WX2` allows flight visibility only when ground visibility isn't reported, as 91.155(d) does. `WX3` says "1 mile visibility" and highlights both the flight and ground limits in 91.157.

**For a later version (P3, neither blocks):**
- **X-16.** The recreational night exception still says "flight or surface visibility of at least 5 statute miles". Those are the rule's own words in 61.101(i)(3), so the note is no looser than the rule, but it reads differently from the first sentence. Possible text: "with the instructor's logbook endorsement for that flight and at least 5 statute miles (the rule says "flight or surface visibility"; the safe reading is both)".
- **X-17.** The student's night solo endorsement must be for that make and model, from training within the 90 days before the flight (61.87(o)(3)). Possible text: "any other student needs night training and a night solo endorsement for that make and model, from training within the preceding 90 days".
