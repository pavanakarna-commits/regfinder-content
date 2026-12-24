# QA re-sign RS-B: content revision v-next (P12, P13, P19, P24, P28, P29; P26 graph check)

- **QA:** studio QA (qa-engineer agent, "RS-B"). I didn't write, review or revise these pathways.
- **Date:** 2026-12-23. **Pack:** 14 (`build/pack/corpus.sqlite`, opened read-only with `mode=ro`; MD5 `55528d80…` before and after).
- **Inputs:**
  - `content/pathways-m2a` @ `9bd7b92`. I worked in a separate worktree, now removed.
  - The change list in `pathways/reviews/RESPONSE.md`, "Content revision v-next", plus a full diff against `75606c6`, the last signed state.
  - The earlier reports `qa/pathways-m2a-QA-A.md`, `QA-B.md` and `recheck1.md`.
  - App `origin/wip/m2a` @ `2d9e9de`: `pipeline/pathways.py`, `docs/PATHWAY-GOLD.md`, `Tests/Fixtures/pathway_gold.json`, and `Sources/Models/Pathway.swift` (the app's summary composition and start-chip trim).
- **Scope:**
  - Every rewritten or removed summary in the six pathways, read against the full cited paragraph and its neighbours.
  - The applied minor notes, the routing questions and the mechanics.
  - P26 as compiled. P26 isn't in my re-sign list; RS-A signed it in `317eb9f`.

## Verdicts

| Pathway | Verdict | Check block |
|---|---|---|
| P12 Which medical? | **FAIL** (RS-B-P12-1) | left empty |
| P13 PIC currency | **PASS** | filled |
| P19 Instrument currency and the IPC | **FAIL** (RS-B-P19-1) | left empty |
| P24 Private + IR to commercial ASEL | **FAIL** (RS-B-P24-1, RS-B-P24-2) | left empty |
| P28 Commercial + IR to ATP / R-ATP | **FAIL** (RS-B-P28-1) | left empty |
| P29 Airline pilot qualification | **PASS** | filled |

- **Signed files:** on P13 and P29 the check block now reads `{"by": "studio QA", "at": "2026-12-23", "packVersion": 14, "cfiReviewed": false}`. Nothing else in those files changed (3 lines per file).
- **Every FAIL has the same cause:** trimming a summary dropped a condition, so the sentence now reads as allowing something the rule prohibits. RS-B-P24-2 is the exception: that gap was already there and both earlier passes missed it.

## FAIL issues and exact fixes

How I verified the fixes:
- I applied all of them to a scratch copy of the 14 pathways.
- `pathways.py check` (wip/m2a `2d9e9de`) gives **0 errors** and 701 spans.
- My own span checker: **175/175 OK** across P12, P19, P24, P28 and P26.
- My view checker: every view is valid and grounded. Composed word counts: P12 150, P19 150, P24 150 (Part 61 view) and 138 (Part 141 view), P28 120 and 146.
- Gold: all 7 expected graphs and all 42 must-cite rows still match. No cite is added or removed; only spans are added inside existing cites.

### RS-B-P12-1 (MAJOR): D8 "BasicMed: a driver's license instead" lost "U.S."
- 61.113(i) allows BasicMed only if "the pilot holds a valid U.S. driver's license". The highlight shows that.
- The v2 summary said "using a U.S. driver's license". The trimmed one says "a driver's license".
- A pilot whose only licence is foreign, such as an FAA private pilot living abroad, would read D8 as allowing BasicMed. The rule prohibits it.

**Fix (summary only; P12 goes to 150 words):**
```json
"summary": "BasicMed: a valid U.S. driver's license instead, within aircraft, passenger, altitude, speed and country limits."
```

### RS-B-P19-1 (MAJOR): I4 now reads as allowing an IPC in an aviation training device
- 61.57(d)(2) allows the IPC in only three places:
  - (i) "an aircraft that is appropriate to the aircraft category";
  - (ii) "a full flight simulator or flight training device that is representative of the aircraft category";
  - (iii) gliders.
  
  An ATD isn't on that list.
- The v2 summary said "in an aircraft of that category or a representative simulator or flight training device". The trimmed one says "in an aircraft or representative simulator or training device". That drops "flight" from "flight training device", and drops the aircraft category.
- In the composed summary, I4 comes right after I2, "Simulators and training devices representing the category count". For currency, 61.57(c)(2) does include ATDs.
- So a pilot reads that the IPC can be done in an ATD (AATD/BATD). Whether an ATD can be used for the IPC is one of the most common IPC questions.

**Fix (summary only; P19 goes to 150 words):**
```json
"summary": "It covers the applicable ACS areas in a category-appropriate aircraft, full flight simulator or flight training device."
```

### RS-B-P24-1 (MAJOR): R5c lost "training"
- 61.129(a)(3)(ii) requires "10 hours of training in a complex airplane, a turbine-powered airplane, or a technically advanced airplane". The highlight says "of training".
- The v2 summary started "The training includes 10 hours…". The trimmed one says "10 hours in a complex, turbine or technically advanced airplane."
- In the composed Part 61 summary, it is a sentence of its own after R5. Read alone, it says any 10 hours in a TAA count, including solo or PIC time. The rule prohibits that.
- This is the common "do my complex/TAA hours have to be dual?" question, gold PG-070.
- The Part 141 counterpart D4 ("Dual training includes … 10 complex, turbine or TAA") is correct.

**Fix (summary only):**
```json
"summary": "10 hours of training in a complex, turbine or technically advanced airplane."
```

### RS-B-P24-2 (MAJOR; already in v2, not caused by trimming): R8 and D6 leave out "with an authorized instructor on board"
- **The rules:**
  - 61.129(a)(4): "Ten hours of solo flight time in a single engine airplane or 10 hours of flight time performing the duties of pilot in command in a single engine airplane **with an authorized instructor on board**".
  - App. D 5(a) says the same for the Part 141 course.
- **The chart:** both the highlight and the summary stop at "performing the duties of pilot in command". The summaries say "10 hours solo or performing PIC duties".
- **Who is misled:** a commercial applicant who flew 10 hours as pilot in command with a non-instructor passenger, including the long cross-country, reads this as meeting (a)(4). The rule prohibits that: the time must be solo, or with an instructor on board.
- **History:** this is the well-known "solo with a passenger" question for the commercial. QA-A and recheck 1 passed these nodes. SPEC-2 §6.2 asks that every condition in the cited paragraph that changes the answer be shown.

**Fix (R8, Part 61 view):**
- Cite `14 CFR 61.129` `(a)(4)`: add a second span `with an authorized instructor on board`.
  - It occurs once and is 6 words.
  - Cite coverage is 164/371 = 44%.
- Summary (Part 61 view goes to 150 words with the R5c fix):
```json
"summary": "10 hours solo, or performing PIC duties with an instructor, including a 300 nm, three-point cross-country with one point at least 250 nm straight-line away."
```

**Fix (D6, Part 141 view):**
- Cite `14 CFR Part 141, Appendix D to Part 141` `Section 5(a)`: add a second span `with an authorized instructor on board`.
  - It occurs once and is 6 words.
  - Cite coverage is 171/367 = 47%.
- Summary (Part 141 view goes to 138 words):
```json
"summary": "10 hours solo, or performing PIC duties with an instructor, including a three-point cross-country with one segment of at least 250 nm straight-line."
```

### RS-B-P28-1 (MAJOR): RA2 lost "authorized" (the § 61.169 letter of authorization)
- 61.160(b)(1) and (c)(1) require a degree from an institution "that has been issued a letter of authorization by the Administrator under § 61.169".
- The v3 summary said "Graduates of an authorized aviation degree program…". The trimmed one says "Aviation-degree graduates trained in the school's approved course". "Approved course" means the Part 141 curriculum, not the letter of authorization.
- A graduate of an aviation degree at a school with Part 141 flight training but without a letter of authorization would read RA2 as qualifying at 1,000 or 1,250 hours. The rule prohibits that.

**Fix:**
- Cite `14 CFR 61.160` `(c)(1)`: add a second span `issued a letter of authorization by the Administrator`.
  - It occurs once and is 8 words.
  - Coverage is 103/197 = 52%.
  - This makes the condition visible for the associate's route too. Today only (b)(1) highlights it.
- Summary (the Part 141 view goes to 146 words):
```json
"summary": "Aviation-degree graduates of an authorized school, trained in its approved course: 1,000 hours (bachelor's, 60 credits) or 1,250 (associate's or bachelor's with at least 30 credits)."
```
- **Why this is correct in law:**
  - Associate's: (c)(2) requires "at least 30".
  - Bachelor's with 30 to 59 credits: (d) requires "fewer than 60 … but at least 30" and "otherwise satisfies … paragraph (b)". That includes (b)(1), so a bachelor's degree is required.
  - Bachelor's with 60 or more: it qualifies at 1,000 hours, so it qualifies at 1,250 too.

**After the fixes:**
- Re-check only P12 D8, P19 I4, P24 R5c/R8/D6 and P28 RA2, plus the mechanics.
- **P26:** it embeds P24, so its compiled S24/R5c, S24/R8 and S24/D6 change.
  - P26 must be re-checked, and its RS-A signature (`317eb9f`) re-done.
  - RS-A judged the embedded P24 nodes not permissive. I disagree on R5c and R8/D6, for the reasons above.
  - The PG-001 snapshot (span texts) must be regenerated, because S24/R8 and S24/D6 gain a span.
- **Gold:** the expected-graph cite lists are unchanged. Only the `version` headers change when the versions are bumped.

## 1. Changed nodes, read against the cited text

**P12 (v3).** Rewritten: D1–D9, D9b, D11. Summary removed: D5b, D6b, D10.
- **D1:** correct. The (a)(1)(i) span is now the full paragraph, "When exercising the pilot-in-command privileges…". It's 11 words, so it's exempt from the cap.
- **D2, D3, D4:** correct. They keep "(not balloon or glider)", "unless on BasicMed" and "not PIC or required crew".
- **Durations:** I printed the 61.23(d) table and matched every `occurrence` to its row.
  - D5: first class for ATP PIC is 12/6 months, rows (1)(i) and (ii).
  - D6: second class is 12 months, row (2)(i).
  - D7: third class is 60/24 months, rows (3)(i) and (ii).
- **D5b/D6b without summaries:** the composed text now says only "Second class: 12 calendar months". For private privileges that is the restrictive direction; the label and highlight carry the longer periods.
- **D9 and D9b:** correct. "a special issuance" and "an application" are broader than "the most recent", which is the restrictive direction.
- **D8:** see RS-B-P12-1.
- **D11:** see recommendation 1.

**P13 (v5).** N1–N7 rewritten.
- **N1–N4:** correct.
  - N3 keeps the examiner / check airman / Armed Forces scope (QA-B's R4 P13-1). It narrows "practical test" to examiners, which is the restrictive direction.
- **N6:** keeps the multi-pilot trigger, sole manipulator, and type (recheck 1's R1-P13-1).
- **N7:** "otherwise as above" points at N6.
  - N7 is N6's only child, and it is composed directly after it (`Pathway.swift` intro step).
  - N7's own highlight shows "within the preceding 90 days" and "same category, class, and type".
  - So the night rule doesn't lose the type condition that QA-B's P13-1 fixed.
- **N5:** see recommendation 2.

**P19 (v3).** Rewritten: I1, I6, I2–I5.
- **I1:** correct. "in the aircraft category being kept current" matches 61.57(c)(1) "as appropriate, for the instrument rating privileges to be maintained".
- **I6:** correct. Dual controls, adequate vision, and a private pilot certificate with category and class. Leaving out the throwover wheel and the competent observer is the restrictive direction, as RESPONSE.md says.
- **I2, I3, I5:** correct.
- **I4:** see RS-B-P19-1.

**P24 (v3).** Rewritten: R2t, R2, R4, R4b, R5, R5c, R6–R8, R8n, L1, D0, D1, D3–D7. Summary removed: R1, R3, R3g, R9, D2. The removed nodes are label-only and their labels are accurate.
- **Correct:** R2t, R2, R4, R4b, R5 (with the 5 single-engine hours), R6, R8n, L1, D0, D1, D3, D4, D5, D7.
- **R5c:** see RS-B-P24-1.
- **R8 and D6:** see RS-B-P24-2.
- **R7 and D4 "prep":** see recommendation 3.

**P28 (v4).** Rewritten: R1, R2, R3, F1–F3, RA, RA2–RA4, MA. Summary removed: M0.
- **Correct:** F1, F2, F3, RA (the flag covers the military conditions), RA3, RA4 (QA-B's P28-2 scope kept) and MA.
- **R3:** see recommendation 4.
- **RA2:** see RS-B-P28-1.

**P29 (v3).** Q1–Q9 rewritten.
- **Q6:** correct in law. It adds 61.23(a)(1)(iii) and "from the 60th birthday".
- **Q1, Q2, Q5, Q7, Q8, Q9:** correct.
- **Q3 and Q4:** see recommendations 5 and 6.

**Numbers:** every number in every summary is in a highlighted span of the node or an ancestor, per view (my own checker). Label numbers are grounded too.

## 2. Applied minor notes, checked for correctness in law

| Note | Result |
|---|---|
| P29 Q6: first class from the 60th birthday (QA-B rec. 1) | Correct. 61.23(a)(1)(iii). |
| P12 D1: pilot-in-command span (QA-B rec. 2) | Correct. The span is the full (a)(1)(i) paragraph. |
| P19 I1: category (QA-B rec. 4) | Correct. 61.57(c)(1). |
| P19 I6: safety pilot vision and dual controls (QA-B rec. 4) | Correct. 91.109(c)(2) and (c)(3), restrictive direction. |
| P24 D4: 5 of the 10 instrument hours in a single-engine airplane (QA-A minor) | Correct. App. D 4(b)(1)(i). |
| P04 L3 "type rating not limited to VFR" (seen as S04/L3 in P26) | Correct. 61.195(c). |

## 3. P26 compiled graph

| Check | Result |
|---|---|
| Edges into `A` | Only `[["S24/M0","A"]]`, in the full graph and in both views. The only S24 → outside edge is `S24/M0 → A`. |
| `S04/O1` | `"optional": true`. Edges `S04/M0 → S04/O1 → S04/L4`. No mandatory node depends on it. |
| Headline summary | 76 words in each view. S10/M0, S10/M1, S18/M0, S24/M0, A, S04/M0 and S04/O1 are correct against 61.83(a)/(c), 61.103(a), 61.65(a)(1), 61.123(a), 61.63(c), 61.183(a)/(c)(1) and 61.191(a)/(b). |
| Views | Part 61 view: 61 nodes, 98 edges. Part 141 view: 61 nodes, 99 edges. Both are acyclic, connected and grounded. |
| Embedded P24 | Inherits RS-B-P24-1 and RS-B-P24-2 in its chart (S24/R5c, S24/R8, S24/D6). These don't reach the headline summary. **Re-check P26 after the P24 fix.** |

## 4. Routing questions (not legal content)
- I read all of them: P12 17, P13 15, P19 15, P24 16, P28 16, P29 15. **None implies a wrong answer.**
- The questions are routing vectors only; the app doesn't display them.
- Questions that lean on common pilot phrasing, all acceptable:
  - "when does my first class medical turn into a third class";
  - "what medical do I need for a student pilot certificate";
  - "grace period for instrument currency". The chart answers it correctly: I6 says no IFR as PIC once lapsed.
  - "1000 hours in 121 operations before captain". It names the most common route, and Q3/Q4 show the rest.

## 5. Mechanics

| Check | Result |
|---|---|
| `pipeline/pathways.py check` (app `origin/wip/m2a` @ `2d9e9de`, detached worktree, now removed) against pack 14 | **0 errors**, 14 pathways, 696 spans, exit 0, before and after signing. The only warnings are "check.at missing". |
| My own exact-substring checker (reads `block`/`tbl` directly, no pipeline code) | **508/508 spans pass** in all 14 files. My six have 215. Every span is an exact substring of a block or table cell with that `path`, unique or with a valid `occurrence`, and 3–60 words. Every cite has 1–3 spans, every key is `active`, and no cite is over the 60% cap. The 61.23(d) table `occurrence` values in P12 D5–D7 and P29 Q8 hit the intended rows. |
| Part 61 and Part 141 views (my own code, porting `AnswerLayout` from `Pathway.swift`) | Each view is valid: acyclic, connected, every `anyOf` has ≥ 2 members, no alternative appears in an edge, every summary is grounded, and every `startAt` id is present. P24: 16 nodes/15 edges (Part 61), 14/13 (Part 141). P28: 12/15 and 13/17. P12, P13, P19 and P29 have a single view. Composed word counts match RESPONSE.md: P12 148, P13 147, P19 148, P24 145/135, P28 120/149, P29 147. |
| Gold set (`PATHWAY-GOLD.md` @ `2d9e9de`) | The expected graphs for P12, P13, P19, P24, P26, P28 and P29 match the compiled files: version, node count, ids and order, kinds, basis tags, `optional`, cites, `anyOf` and flags. All 42 positive rows for these pathways have their must-cites shown, with the chip and basis applied using the app's trim and `hasPrefix` rule. PG-072's must-not-cite (61.65) is trimmed. Mutation tests: a dropped cite, a wrong must-not-cite and a lost Part 141 basis were all caught. `extract_pathway_gold.py` regenerates an identical fixture. |

## Recommendations (non-gating)
1. **P12 D11:** "medication" replaced v2's "treatment". 61.53(a)(2) is "medication or receiving other treatment". Use "condition or treatment" (same word count). This isn't gating, because (a)(1) covers the condition itself.
2. **P13 N5:** trimming dropped "in training". 61.56(g) requires "undergoing training for a certificate". This isn't gating, because a current solo endorsement already means training within the last 90 days (61.87(n)/(p)). Suggested: "A student pilot in training with a current solo endorsement needs none." (+2 words)
3. **P24 R7:** trimming dropped "in a single-engine airplane". The 3 hours of prep are in the airplane (61.129(a)(3)(v)), not a device; the highlight shows this. **P24 D4** "3 hours prep within 60 days" has the same pattern, plus "of the test" (RS-A note 1). P24 is at 150 words after the fixes, so do this in the next revision, with a matching trim elsewhere.
4. **P28 R3:** trimming dropped "after the program". The 60 months apply only after the CTP (61.39(a)(1)(ii)). This isn't gating, because R1 puts the CTP before the knowledge test on this path.
5. **P29 Q3:** "1,000 hours, such as Part 121 SIC time" was in v2 too. 121.436(a)(3) is a closed list: 121 SIC, or PIC in 91.1053(a)(2)(i) or 135.243(a)(1) operations. Suggested: "1,000 hours in qualifying roles, such as Part 121 SIC time." (P29 goes to 150 words)
6. **P29 Q4:** "aircraft needing more than one pilot" replaced "an operation requiring more than one pilot" (121.436(c)(2)). This is narrower, so restrictive. Use "operations requiring more than one pilot".
7. **RESPONSE.md, P26 row:** this agrees with RS-A note 4. The S10/M1 and S24/M0 headlines didn't change.

## Scripts
I ran my own scripts from a private scratch folder (not committed):
- an exact-substring span and coverage checker;
- a view, grounding and composed-summary checker (a port of `AnswerLayout`);
- a gold expected-graph and must-cite comparator, mutation-tested;
- a fix-apply script for the scratch copy.

Note: the session scratchpad root is shared with another QA agent, and some of my first scripts were overwritten mid-run. I re-created them in a private sub-folder and re-ran every check from there. All the results above come from those re-runs.
