# Cross-check E: P27 to P34 as corrected

- **QA:** qa-engineer agent. I wrote none of this content.
- **Date:** 2026-12-28. **Content:** `a1619af` on `wip/live-corrections-audit`, compared with `8136c4e` and with `qa/audit-E.md`.
- **Pack:** 21, opened read-only.
- **Severity:** P0 = states wrong law. P1 = could lead someone to break a rule, or to believe they qualify when they don't. P2 = incomplete in a way that matters. P3 = wording, or a condition the card's own highlight, summary or note already shows. Only P0 or P1 fails a pathway.

## Result

| Pathway | Decision at a1619af | P2 | P3 |
|---|---|---|---|
| P27 v4 Military helicopter to airline | **PASS** | X-1 | X-5, X-6 |
| P28 v7 Commercial and instrument to ATP | **PASS** | none | none |
| P29 v4 Airline pilot qualification | **PASS** | none | X-7 |
| P30 v4 Military pilot to FAA certificates | **PASS** | none | none |
| P31 v4 Foreign license to U.S. private | **PASS** | none | none |
| P32 v5 Part 135 PIC minimums | **PASS** | X-2 | X-8 |
| P33 v5 Sport pilot and sport instructor | **PASS** | X-3, X-4 | X-9, X-10 |
| P34 v3 Part 107 | **PASS** | none | none |

No P0 or P1. All 6 P1s and all 15 P2s in audit E are fixed. X-3 is a new gap opened by the fix to E-16, and X-4 by shortening P33 M2. A PASS covers this exact version; changed text needs a fresh look.

## P2, with replacement text

**X-1. P27 M1 summary doesn't say what you apply for.** The app joins summaries without labels, so the paragraph opens "U.S. military pilots ... can apply, for the category and class they flew" on a chart about airline jobs. Replace with:

> U.S. military pilots not removed from flying status for proficiency or discipline can apply for a commercial certificate in the category and class they flew, with military records and checks and the military competency knowledge test.

To stay within 200 words, also change M3 to "Then instrument-airplane: training, endorsement and a practical test, no new knowledge test if you hold an instrument rating." and, in M5b, "500 of them cross-country" to "500 cross-country".

**X-2. P32 A3 leaves out "not limited to VFR" for helicopters.** 135.243(c)(4) has the same words the author added to A2 from (b)(4) and 135.603. A3 has them in neither the summary nor the highlight. Replace the end of the summary:

> (50 in flight), plus an instrument rating or an ATP (helicopters: not VFR-limited).

Add the highlight `not limited to VFR` to the 135.243(c)(4) cite. For room, in A2 change "and for air ambulance operations" to "and air ambulance operations".

**X-3. P33 R2 dropped driving orders.** 61.23(c)(2)(i) also requires compliance with "any judicial or administrative order applying to the operation of a motor vehicle". The old summary said "driving restrictions and orders"; the new one says "obey its restrictions", and the highlight stops before the order. "Disqualifying condition" is also not the test in (c)(2)(iv), which is a condition that makes the person unable to fly safely. Replace the summary with:

> FAA medical, or U.S. driver's license (obey its restrictions and driving orders) unless your last medical application was denied, last medical or special issuance suspended, revoked or withdrawn, or you know or should know a condition makes flying unsafe.

Replace the (c)(2)(i) highlight with two: `imposed by that person's U.S. driver's license` and `any judicial or administrative order`.

**X-4. P33 M2 summary lost its subject.** Joined, it reads "At 18, after 150 hours (airplane) and tests." straight after the sport pilot's night training. Nothing says this is the instructor certificate. Replace with:

> Sport instructor: age 18, 150 hours (airplane) and tests. In airplanes, teach (pay allowed) only for sport pilot and sport instructor certificates and privileges.

X-3 and X-4 need room. These make the total exactly 200:

- M1: "(15 with an instructor, 5 solo)" to "(15 instruction, 5 solo)".
- K1: "carrying one person at most" to "carrying one person maximum".
- E2: use X-9.

## P3, with replacement text

- **X-5. P27 M8c.** "A captain needs 1,000 hours" follows the 1,500-hour sentences and can be read as total time. Change it to "A captain needs 1,000 hours in listed roles;". M8b shows the roles.
- **X-6. P27 M1 and M2b highlights stop short.**
  - M1, 61.73(d)(2): `instrument pilot qualified by the U.S. Armed Forces to conduct instrument flying on Federal airways in that aircraft category and class`
  - M2b, 61.129(b)(1): `100 hours in powered aircraft, of which 50 hours must be in airplanes`
  - M2b, 61.129(b)(2)(ii): `50 hours in cross-country flight of which at least 10 hours must be in airplanes`
- **X-7. P29 Q9.** "With listed exceptions" points to a list the card doesn't cite, and the 100 hours read as extra to the operating experience. Add a cite to 121.434(h) with `The following exceptions apply to the consolidation requirement`. Add to the (g) cite `including operating experience required under paragraph (c) of this section`.
- **X-8. P32 L1 and L2** (unchanged cards) lose their meaning when joined. L1: change "The exception needs every listed condition, for example a" to "The VFR airplane exception needs every listed condition, including a". L2: change "on these airplanes" to "on the ATP-required airplanes".
- **X-9. P33 E2.** Joined, the night training reads as if every sport pilot needs it. Replace with: "Night flying needs three hours of night instruction, including a cross-country and 10 full-stop landings, an FAA medical or BasicMed (driver's license not enough), and an endorsement."
- **X-10. P33 K2.** 61.415(e), (f) and (g) also accept an instructor who is "otherwise authorized", for example through a private certificate. The highlights stop before that, so the card looks stricter than the rule. Add `are otherwise authorized to conduct operations in this airspace` to (e), and `are otherwise authorized to operate that aircraft` to (f) and (g).

## The author's own wording

| Card | Finding |
|---|---|
| P32 A2 | Correct. 135.603 requires a helicopter instrument rating or an ATP not limited to VFR, on top of 135.243; (b)(4) says the same for VFR over-the-top. |
| P28 RA2 | Correct. "Partner school" is 61.160(b)(3)(ii) and (c)(3)(ii), and applies to flight training only, as the card says. The training agreement is in the highlight. |
| P27 M1 | Law correct; wording is X-1. |
| P27 M2b | Correct list for 61.129(b), including 5 instrument hours in a multiengine airplane; X-6 for two short highlights. |
| P29 Q6 | Correct: 61.23(a)(1)(ii), (a)(1)(iii), (a)(2)(i). |
| P29 Q8 | Correct for every operation in rows (d)(1)(i) and (ii). A pilot past 60 is always in the 6-month row. |
| P29 Q9 | Correct on type, position and check pilot for both seats; X-7. |
| P30 M3 | Correct. 61.73(b)(3) allows the check or 10 hours. 61.73(f) covers a rating placed on an existing ATP certificate and lists only the checks. The note says so. |
| P33 R2 | X-3. The denial, suspension, revocation and withdrawn special issuance parts are correct. |
| P33 R3, E1 | Correct: 61.309 ground training or home study, 24 calendar months; 61.325 training and endorsement. |

**Text shortened for room:** P30 M1, P33 L1 and P33 E2 lost no condition. P33 M2 lost its subject (X-4).

## PG-178: the row is wrong

61.73(b) sets the conditions for "a pilot certificate **and ratings** under paragraph (a)", and (a)(3) is the type rating. (b)(3) then requires "one of the following": the check in (i) or the 10 hours in (ii). So a commercial holder adding a type rating needs one of them, and the chart must show both. The row was written when M3 cited only (a)(3) and (e).

- **Must-not-cite:** remove 61.73(b)(3)(i) and (b)(3)(ii).
- **Must-cite:** add both. The question asks about "my military checks", which is (i), and (ii) is the alternative.
- **Keep 61.73(b)(2) in must-not-cite.** The test is still a condition of (b), but this person passed it to get the commercial. The chip rightly hides that step, and (d) adds no test for the instrument rating.
- 61.73(f) goes in neither column. It applies to an ATP certificate, which this person doesn't hold.

Replacement row:

`| PG-178 | I already have my commercial from military competency, can I add an instrument rating and a type rating from my military checks? | P30 | FAA commercial (military rules) | 61.73(d)(1); 61.73(d)(2); 61.73(e); 61.73(a)(3); 61.73(b)(3)(i); 61.73(b)(3)(ii) | 61.73(b)(2) |`

Make the same change to PG-178 in `Tests/Fixtures/pathway_gold.json`. Otherwise `goldStartChipsTrimToTheMustCites` should fail once this content ships. The expected graph for P30 in `docs/PATHWAY-GOLD.md` is still v3, so regenerate the graphs for the changed pathways too.

## Checks run

- Read every changed card in P27 to P34 against its whole section in the pack, and each joined summary.
- Compiler on an export of `a1619af`: 35 pathways, 1,708 highlights, 0 errors.
- Own highlight check on P27 to P34: 403 highlights, all present in active sections. 12 occur more than once in a table; each names occurrence 1, which is the right row.
- Gold rows for P27 to P34 replayed with a script that copies the app's start-chip trimming: 49 rows. `8136c4e` has no misses. `a1619af` misses only PG-178, on (b)(3)(i) and (ii).
- Every replacement above, applied together to a scratch copy: compiler 0 errors; summaries P27 200 words, P32 199, P33 200; the same single gold miss.
- Not run: app build, Swift tests, simulator. The author's branch and PATHWAY-GOLD.md were not edited.

## Final

Content: `50fa317` on `wip/live-corrections-audit`, checked 2026-12-28. **This section replaces the results above for sign-off.**

| Pathway | Final at 50fa317 | Change since a1619af |
|---|---|---|
| P27 v5 | **PASS** | X-1, X-5, X-6 applied |
| P28 v7 | **PASS** | none, file identical |
| P29 v5 | **PASS** | X-7 applied |
| P30 v4 | **PASS** | none, file identical |
| P31 v4 | **PASS** | none, file identical |
| P32 v6 | **PASS** | X-2, X-8 applied |
| P33 v6 | **PASS** | X-3, X-4, X-9, X-10 applied |
| P34 v3 | **PASS** | none, file identical |

- **Only what was asked for changed.** Every label, summary, cite, highlight, note and edge in the four changed files equals the copy I tested. The only other differences are the version number and the authoring line.
- **Trimmed text keeps its meaning:** P27 M3 and M5b, P32 A2, P33 M1 and K1. In P33 M1, "15 instruction" is 61.313's 15 hours of flight training from an instructor, and R4 shows the full wording.
- **P33 R2 against 61.23(c)(2):** all four conditions are there. (i) license restrictions and driving orders; (ii) last medical application; (iii) last medical suspended or revoked, or special issuance withdrawn; (iv) knowing, or having reason to know, of a condition that makes flying unsafe.
- **P27 M8c against 121.436:** correct. The 1,000 hours must be in the roles listed in (a)(3), and (c) allows 500 military hours, only as pilot in command, in those aircraft, in operations needing more than one pilot. M8b, the captain step, cites the list.
- **Checks:** compiler 0 errors (35 pathways, 1,723 highlights). My highlight check: 410 in P27 to P34, all present in active sections. Gold rows: PG-178 is still the only miss, and it needs the row change above.
- **Independence:** I drafted the replacement sentences in X-1 to X-10, so for those lines this is a re-read by their author, not a second opinion. The rest of the text is not mine.

One P3, not blocking, for the next version:

- **X-11. P33 M2.** "150 hours (airplane)" can be read as 150 hours in airplanes. 61.411 asks for 150 hours as a pilot, 50 of them in a single-engine airplane, and C4 shows that. Same length: "Sport instructor (airplane): age 18, 150 hours and tests."

## P14 WX4

Independent check of the new ending for the `WX4` note (X-8 and X-9 in `qa/cross-D.md`, `21afa62`). I wrote none of that text. I read the whole card: label, summary, full note and highlights.

**Result: FAIL, on one P1 in the older part of the note.** The new ending fixes X-8 and X-9 correctly. X-13 to X-15 are improvements to make in the same edit.

- **X-12 (P1). The 3-mile limit can be read as met by either visibility.** 61.101(e)(9) and 61.315(c)(12) bar flying "when the flight **or** surface visibility is less than 3 statute miles", so either one below 3 is enough to stop the flight. The note turns that into a minimum: "Recreational pilot: 3 statute miles flight or surface visibility", and the same for sport. With 4 miles in flight and 2 reported at the surface, a pilot could read that as legal. The highlights on the card quote the rule correctly, but the note contradicts them. The student sentence doesn't say which visibility counts, and 61.89(a)(6) uses the same "flight or surface" test.
- **X-13 (P2). The recreational night exception leaves out the endorsement.** 61.101(j) requires the pilot to meet the 61.87 knowledge and training requirements, and to carry a logbook endorsed "for each flight". The note says only "under an instructor's supervision", next to a sport pilot sentence that does name its endorsement.
- **X-14 (P2). Other student pilots are missing from the night list.** The note names only a student seeking a sport pilot certificate. Any other student needs the night training and night solo endorsement in 61.87(o), not just 5 miles.
- **X-15 (P3). "On a sport pilot endorsement" is slightly narrow.** Since the 2025 rule, 61.321(b) grants single-engine airplane and helicopter privileges by practical test, not by a 61.321(a) endorsement. "With sport pilot privileges" covers both.

Replace the whole note with:

> These apply on top of the airspace minimums; the higher one governs. None of these pilots may act as pilot in command if either the flight visibility or the surface visibility is below: student pilot, 3 statute miles by day and 5 at night; recreational pilot, 3 statute miles; sport pilot, 3 statute miles. All three also need visual reference to the surface. A pilot with a recreational certificate or higher follows the sport pilot limits in this note too when relying on a driver's license alone (no medical certificate or BasicMed), or when flying with sport pilot privileges instead of a category and class rating. Night flying as pilot in command has its own limits: a student seeking a sport pilot certificate may not; any other student needs night training and a night solo endorsement; a recreational pilot may not between sunset and sunrise, except solo under an instructor's supervision toward another certificate or rating, with the instructor's logbook endorsement for that flight and flight or surface visibility of at least 5 statute miles; and a sport pilot needs the night training and endorsement, and a medical certificate or BasicMed.

On a scratch copy of `50fa317` this compiles with 0 errors.

### What was asked

| Question | Answer |
|---|---|
| Who falls under sport limits | The new ending is right for every row of the 61.303(a) table. Limits apply to rows (1)(iii), (2)(ii), (2)(iii) and (3)(iii). They don't apply to a rated pilot with a medical certificate, (1)(ii), or a rated glider or balloon pilot with neither document, (3)(ii). Treating BasicMed as separate from "only a driver's license" fits 61.113(i) and 61.101(k). |
| Sunset or night | Right. 61.101(e)(6) and (i)(3) say sunset to sunrise. The student and sport rules say night, which `W` defines from 14 CFR 1.1. |
| 5 statute miles | Right. The recreational exception in (i)(3) says "the flight or surface visibility is at least 5 statute miles", and the replacement keeps those words. The student's 5 miles at night is 61.89(a)(6). |
| Anything read as allowing what is forbidden | Yes: X-12, and to a lesser degree X-13 and X-14. |
| 91.155 | Right. "On top of the airspace minimums; the higher one governs" holds for every row, including 5 miles at or above 10,000 feet MSL. |
| Agreement with P33 | The charts agree on 3 miles, night training, endorsement, and medical certificate or BasicMed. P33 `L3` says "3 statute miles visibility" and highlights the rule's own words, so it doesn't have the X-12 problem. |


### Applied text

The author's commit is **`78b6d73`** (P14 v6). Its note is the old start plus the `21afa62` ending, word for word. Apart from the version, the authoring line and the P14 notes file, nothing else changed since `50fa317`, and it compiles with 0 errors.

**P14 at `78b6d73`: FAIL** on X-12. It needs the replacement note above, then a check of that one note.

### Two points from the author, and the final text

`78b6d73` differs from `50fa317` only in `pathways/P14.json` and `pathways/notes/P14.md`. It still fails on X-12, whatever the answer to these two points.

**1. "Sport pilot endorsement" or "sport pilot privileges": not a P1, but the wider wording is better.** X-15 stays P3. A pilot who adds single-engine airplane or helicopter privileges under 61.321(b) takes a practical test, but the privilege is still recorded by a logbook endorsement: the FAA's explanation of the 2025 rule says so (90 FR 35125), and 61.317 works the same way. So the current words do describe that pilot. They could still be misread by someone who thinks "I took a practical test, not an endorsement". The wider wording catches nobody 61.303(a) leaves out:

- Rated, with a medical certificate, row (1)(ii): not caught, because the pilot has the rating.
- Rated for a glider or balloon, with neither document, row (3)(ii): not caught, for the same reason.
- Not rated, rows (1)(iii), (2)(iii) and (3)(iii): caught, as the table requires.

**2. BasicMed: the note is right.** The table is silent on it, but BasicMed is a separate way to use private or recreational privileges, not "only a U.S. driver's license".

- 61.23(c)(1) lists the two separately: sport privileges in (ii), and private or recreational privileges under 61.113(i) in (v). Each has its own conditions, in (c)(2) and (c)(3).
- 61.113(i) and 61.101(k) let the pilot fly under their own certificate's limits, and don't mention 61.315.
- The FAA describes it that way: pilots who "complied with BasicMed to operate basic general aviation aircraft using private pilot privileges" may now choose "sport pilot privileges and a driver's license" instead (90 FR 35106).
- 61.329(b) accepts either a medical certificate or BasicMed for sport pilots at night, as the note says.
- BasicMed doesn't lift the sport limits for a pilot without the rating. The note's second condition covers that pilot whatever medical they hold.

**Final `WX4` note: PASS as text.** This is the same text as above, X-12 to X-15 included. Apply it word for word, replacing the whole note:

> These apply on top of the airspace minimums; the higher one governs. None of these pilots may act as pilot in command if either the flight visibility or the surface visibility is below: student pilot, 3 statute miles by day and 5 at night; recreational pilot, 3 statute miles; sport pilot, 3 statute miles. All three also need visual reference to the surface. A pilot with a recreational certificate or higher follows the sport pilot limits in this note too when relying on a driver's license alone (no medical certificate or BasicMed), or when flying with sport pilot privileges instead of a category and class rating. Night flying as pilot in command has its own limits: a student seeking a sport pilot certificate may not; any other student needs night training and a night solo endorsement; a recreational pilot may not between sunset and sunrise, except solo under an instructor's supervision toward another certificate or rating, with the instructor's logbook endorsement for that flight and flight or surface visibility of at least 5 statute miles; and a sport pilot needs the night training and endorsement, and a medical certificate or BasicMed.

With it applied to `78b6d73`, all 35 pathways compile with 0 errors. I wrote the X-12 to X-15 changes, so this PASS is not an independent one for those words.
