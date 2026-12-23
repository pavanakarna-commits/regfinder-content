# Re-sign 2: fixes from RS-A / RS-B (P01, P12, P19, P24, P26, P28)

- **QA:** studio QA (qa-engineer agent). I didn't write, review or revise these pathways.
- **Date:** 2026-12-23. **Pack:** 14 (`build/pack/corpus.sqlite`, opened read-only with `mode=ro`; MD5 `55528d80…` before and after).
- **Inputs:**
  - `content/pathways-m2a` @ `99bd8bf`, pulled. I worked in my own detached worktree (`build/qa-rs2-content`), which is now removed.
  - `qa/pathways-m2a-resign-RS-A.md` and `RS-B.md`, and the latest section of `pathways/reviews/RESPONSE.md` ("Re-sign fixes").
  - App `origin/wip/m2a` @ `21131c8`: `pipeline/pathways.py`, `docs/PATHWAY-GOLD.md`, `Tests/Fixtures/pathway_gold.json`, `scripts/extract_pathway_gold.py`, `Sources/Models/Pathway.swift`. I used a temporary detached worktree, now removed.
- **Scope:**
  - Every RS-A / RS-B fix, and the non-gating notes the author applied.
  - Every node and every summary sentence of the six pathways, re-read against the full cited paragraph and its neighbours. That includes all 24 P24 nodes as P26 embeds them.
  - A diff of every summary against the last signed text (`75606c6`), to find each qualifier the 150-word trim removed.
  - The P26 compiled graph, and the mechanics.
- I didn't touch P02, P03, P04, P10, P13, P18, P27 or P29.

## Verdicts

| Pathway | Verdict | Check block |
|---|---|---|
| P01 v6 Endorsements a CFI gives a student | **PASS** | filled |
| P12 v4 Which medical? | **FAIL** (RS2-P12-1) | left empty |
| P19 v4 Instrument currency and the IPC | **FAIL** (RS2-P19-1) | left empty |
| P24 v4 Private + IR to commercial ASEL | **FAIL** (RS2-P24-1) | left empty |
| P26 v5 Zero to commercial SEL + MEL and CFI | **FAIL** (inherits RS2-P24-1 through S24/R7 and S24/D4; its graph checks all pass) | left empty |
| P28 v5 Commercial + IR to ATP / R-ATP | **FAIL** (RS2-P28-1) | left empty |

- **P01:** the check block now reads `{"by": "studio QA", "at": "2026-12-23", "packVersion": 14, "cfiReviewed": false}`. Nothing else changed (3 lines).
- **Check blocks:** 9 of the 14 pathways now carry one: P01, P02, P03, P04, P10, P13, P18, P27 and P29. **P12, P19, P24, P26 and P28 don't.**
- **Every FAIL has the same cause:** a summary leaves out a qualifier that the rule makes a condition, so the sentence now allows something the rule prohibits.
  - P12, P19 and P24 R7 lost theirs in the 150-word trim.
  - P24 D4 and P28 RA never had theirs.
- **The fixes:**
  - Every fix changes summaries only. No span or cite changes, so the gold expected graphs only need new version headers.
  - Each fix stays within the 150-word cap, and none removes another qualifier to make room.
  - I applied every fix to a scratch copy and checked it by script (see "Fixes verified").

## 1. RS-A / RS-B fixes: applied and correct in law

| Item | Applied as specified | Correct in law |
|---|---|---|
| RS-A-P01-1, P01 E3 "night training at, and navigation near, the solo airport" + (o)(1) span `at the airport where the solo flight will be conducted` | Yes, word for word | Yes. 61.87(o)(1) and (o)(2) both anchor the training to "the airport where the solo flight will be conducted". The span occurs once and is 10 words. (o)(1) coverage is 105/177 = 59.3%, under the 60% cap. |
| RS-B-P12-1, P12 D8 "a valid U.S. driver's license" | Yes | Yes. 61.113(i). |
| RS-B rec. 1, P12 D11 "condition or treatment" | Yes | Yes. 61.53(a)(2): "medication or receiving other treatment". |
| RS-B-P19-1, P19 I4 "category-appropriate aircraft, full flight simulator or flight training device" | Yes | Yes. These are the 61.57(d)(2)(i) and (ii) places, and an ATD isn't one of them. Read naturally, "category-appropriate" applies to all three. |
| RS-B-P24-1, P24 R5c "10 hours of training in…" | Yes | Yes. 61.129(a)(3)(ii). |
| RS-B-P24-2, P24 R8 / D6 "performing PIC duties with an instructor" + span `with an authorized instructor on board` | Yes, on both nodes | Yes. 61.129(a)(4) and App. D 5(a). Each span occurs once. Coverage is 164/371 = 44.2% (R8) and 171/367 = 46.6% (D6). See note N1 on "authorized". |
| RS-A note 1 / RS-B rec. 3 (part), P24 D4 "within 60 days before the test" | Yes | Yes. App. D 4(b)(1)(v): "within 60 days preceding the date of the test". |
| RS-B-P28-1, P28 RA2 "graduates of an authorized school" + (c)(1) span `issued a letter of authorization by the Administrator` | Yes | Yes. 61.160(b)(1) and (c)(1). The span occurs once; coverage is 103/197 = 52.3%. "Associate's or bachelor's with at least 30 credits" at 1,250 h is right under (c)(2) and (d). |
| RS-B rec. 4, P28 R3 "after the program it counts for 60 calendar months" | Yes | Yes. 61.39(a)(1)(ii): the 60 months apply to applicants who complete the 61.156 program and then pass the ATP multiengine knowledge test. |
| RESPONSE.md P26 row (S10/M1 and S24/M0 headlines unchanged) | Yes | Yes. I confirmed both are unchanged against `75606c6`. |
| RS-B rec. 3, P24 R7 "in a single-engine airplane" | **Not applied** (author deferred it for word budget) | **Now gating:** see RS2-P24-1. I give a fix that stays within the word budget. |

**Diff check.** `99bd8bf` against `95e7fd0` changes exactly the summaries, spans, versions, review strings and check blocks listed in RESPONSE.md. No label, edge, `startAt`, flag or cite list changed.

## 2. Gating issues and exact fixes

### RS2-P12-1 (MAJOR): D9 doesn't say who gives the BasicMed exam
- **The rule:** 61.23(c)(3)(i)(D) requires "a comprehensive medical examination from a **State-licensed physician** during the 48 calendar months before acting as pilot in command". 68.5(a)(2) and (b) say the same.
- **The text:**
  - v2 said "a physician exam every 48".
  - The trim made it "Course every 24 calendar months, exam every 48; …".
  - D10's summary ("The physician follows the FAA checklist") was removed in the same pass. The composed P12 summary now never says "physician".
- **The misreading:** "exam every 48" reads as any medical exam. Pilots commonly ask whether a nurse practitioner or physician assistant can do the BasicMed exam, and the answer is no.
- **The highlight:** the (c)(3)(i)(D) highlight shows the condition. RS-B set the precedent with R5c: a summary that is permissive on its own fails even when the highlight is right.

**Fix (summaries only; P12 stays at 150 words):**
```json
"D9": "Course every 24 calendar months, physician exam every 48; a medical held after July 14, 2006."
"D1": "First class: ATP pilot-in-command, three-pilot flag or supplemental SIC, airline pilots 60 or older."
```
- D1 drops only the list's "and", to stay within 150 words; its meaning is unchanged.
- The D9 highlight already contains "physician": span `comprehensive medical examination from a State-licensed physician during the 48 calendar months`, which occurs once in (c)(3)(i)(D).

### RS2-P19-1 (MAJOR): I6 no longer limits the safety-pilot catch-up to simulated instrument flight
- **The rule:** 91.109(c): "No person may operate a civil aircraft in **simulated instrument flight** unless" a safety pilot with at least a private certificate occupies the other control seat. A safety pilot exists only for simulated instrument flight.
- **The text:**
  - v2 said "in an aircraft **in simulated instrument conditions** with a safety pilot holding at least a private pilot certificate".
  - The trim made it "catch up in a training device, or in an aircraft with dual controls and a safety pilot holding at least a private certificate …".
- **The misreading:** in the composed summary, I1 says the approaches may be flown "actual or simulated". So a lapsed pilot reads I6 as allowing a catch-up in actual IMC with a private-pilot friend as safety pilot.
  - The rule prohibits that. The lapsed pilot can't act as PIC under IFR (I6 itself says so), and a pilot without an instrument rating can't either (61.3(e)).
  - PG-066 is the gold version of this question: "can a safety pilot fix it".
- **The chart:** no I6 highlight carries "simulated". The 91.109(c) intro paragraph isn't cited.

**Fix (summaries only; P19 stays at 150 words):**
```json
"I6": "Once lapsed, you may not act as PIC under IFR or below VFR minimums; catch up in a training device, or in simulated instrument flight with dual controls and a safety pilot holding at least a private certificate for that category and class, with adequate vision."
"I1b": "Tasks also include intercepting and tracking courses."
```
- In I6, "in an aircraft" becomes "in simulated instrument flight". "Flight" still marks this as the aircraft route, as opposed to the training device.
- I1b drops only "The", to stay within 150 words.
- This is a summary-only fix, as v2 was, so the gold cite list is unchanged.
- An optional later improvement: add a `91.109 (c)` cite with the span `in simulated instrument flight`, then update the P19 expected graph.

### RS2-P24-1 (MAJOR): R7 and D4 don't say the 3 hours of checkride prep are in a single-engine airplane
- **The rules:**
  - 61.129(a)(3)(v): "Three hours **in a single-engine airplane** with an authorized instructor in preparation for the practical test within the preceding 2 calendar months".
  - App. D 4(b)(1)(v): "3 hours **in a single-engine airplane** in preparation for the practical test within 60 days preceding the date of the test".
- **The text:**
  - v2 R7 said "Fly 3 hours in a single-engine airplane with an instructor …". The trim made it "3 hours of dual test prep within 2 calendar months."
  - D4 never named the airplane ("3 hours prep within 60 days before the test").
- **The misreading:** "dual test prep" reads as allowing simulator, FTD or AATD time, or time in a twin. Whether the 3 hours can be done in a sim is a common commercial question.
  - The chart invites this reading. R5, right before R7, now says "10 instrument (5 in a single-engine airplane)", which suggests that where no airplane is named, a device counts.
  - Last round, a dropped "flight training device" made a chart permissive (P19 I4). This is the same kind of omission.
- **Why it now gates:** RS-B rated R7 non-gating and the author deferred it. I gate it because of the device reading. R5c set the precedent: a correct highlight doesn't save a summary that is permissive on its own.

**Fix (summaries only; Part 61 view stays at 150, Part 141 view goes from 141 to 144):**
```json
"R7":  "3 hours of dual test prep in a single-engine airplane within 2 calendar months."
"D4":  "Dual training includes 10 hours instrument (5 in a single-engine airplane), 10 complex, turbine or TAA, and 3 hours prep in a single-engine airplane within 60 days before the test."
"R5c": "10 hours of training in complex, turbine or TAA airplanes."
"R4b": "PIC time: 50 hours in airplanes and 50 cross-country (10 in airplanes)."
"R6":  "Dual 2-hour cross-countries, day and night, each over 100 nm straight-line from departure."
"D5":  "Dual 2-hour cross-countries, day and night, each over 100 nm straight-line from departure."
```
- **R5c, R4b and R6** are word-saving trims that drop no qualifier. They save the 4 words R7 needs.
  - R5c: "TAA" is already in its label and in D4. "Of training" is kept.
  - R4b: "includes" becomes a colon.
  - R6: "by" is dropped.
- **D5** gets the same edit as R6, so the two identical sentences stay identical.
- **The highlights already contain "single-engine airplane":**
  - R7: `Three hours in a single-engine airplane with an authorized instructor`, which occurs once in (a)(3)(v).
  - D4: `3 hours in a single-engine airplane in preparation for the practical test within 60 days preceding the date of the test`, which occurs once in 4(b)(1)(v).

### RS2-P28-1 (MAJOR; already in v3): RA leaves out "U.S." for the 750-hour military route
- **The rule:** 61.160(a): "a **U.S.** military pilot or former U.S. military pilot may apply … with a minimum of 750 hours". The RA highlight shows this.
- **The text:** RA says "military pilots at 750 hours". The RA flag lists further conditions (records, flying status), but not U.S. service.
- **The misreading:** a foreign military pilot who holds FAA commercial and instrument certificates reads RA as allowing a restricted ATP at 750 hours. The rule prohibits it.
  - The rules draw this line elsewhere too: 61.159(a)(5)(ii) names foreign military pilots separately.
  - This is the same qualifier as RS-B-P12-1, and the brief lists "U.S." among the qualifiers to hunt.

**Fix (summary only; Part 61 view goes from 123 to 124, Part 141 view from 149 to 150):**
```json
"RA": "Restricted ATP: age 21; U.S. military pilots at 750 hours, anyone at 1,500 with 200 cross-country."
```
Span already present: `a U.S. military pilot or former U.S. military pilot may apply` (61.160(a), once).

### P26 v5: FAIL through P24 only
- P26 embeds P24 v4 node for node, so its chart shows S24/R7 and S24/D4 with the RS2-P24-1 gap. These nodes don't reach the P26 headline summary, which stays at 76 words.
- Everything else in P26 passes (section 3). After the P24 fix, bump P26 to v6 and re-check only S24/R4b, R5c, R6, R7, D4 and D5 plus the mechanics.

## 3. P26 compiled graph (P24 v4 embedded)

| Check | Result |
|---|---|
| Node `A` follows S24/M0 | Edges into `A`: only `[["S24/M0","A"]]`. This holds in the full graph and in both views, and in each view `A`'s only predecessor is S24/M0. The only S24 → outside edge is `S24/M0 → A`. Out of `A`: the 10 S04 roots. |
| `S04/O1` optional | `"optional": true`. Edges `S04/M0 → S04/O1 → S04/L4`; no mandatory node depends on it. |
| Embedded P24 nodes | All 24 S24 nodes are identical to compiled P24 v4: kind, label, summary, basis, cites, and span texts for every span. Every node is right except S24/R7 and S24/D4 (RS2-P24-1). Inbound: S18/M0 → all 21 S24 roots. |
| Views | Part 61: 61 nodes, 98 edges. Part 141: 61 nodes, 99 edges. Both are acyclic, connected and grounded. Every `startAt` chip is in a view. |
| Own nodes | `A` ("an endorsement and a practical test, with no minimum training time") is correct against 61.63(c)(1)–(3). The headline summary (76 words) is unchanged and correct. |

## 4. Qualifier hunt: what I checked and what's left (non-gating)

I diffed every summary of the six pathways against `75606c6`, and read each sentence for dropped words about who, where, "only", "authorized", time limits, "with an instructor", type and category.

**Restored and correct:**
- "the solo airport" (P01 E3)
- "U.S." (P12 D8)
- "flight training device" and category (P19 I4)
- "training" (P24 R5c)
- "with an instructor" (P24 R8, D6)
- "authorized school" (P28 RA2)
- "after the program" (P28 R3)
- "before the test" (P24 D4)

**Still intact:**
- P01 E5a "only to practise"
- the 90-day limits in E2, E3, E6 and E6b
- E8 "2 calendar months"
- P12 D3 "unless on BasicMed" and D4 "not PIC or required crew"
- P19 I1 "6 calendar months before the month of the flight" and "in the aircraft category"
- P19 I3 "only an IPC"
- P28 RA4 and F2 "SIC doing PIC duties"

**Non-gating notes (for the next revision, when the word budget allows):**
- **N1, P24 R8 / D6:** "with an instructor" shortens "with an **authorized** instructor **on board**". This is the wording RS-B specified. "Performing PIC duties with an instructor" naturally means aboard, and the highlight has the full phrase, so it doesn't gate. If words free up, use "with an authorized instructor aboard".
- **N2, P24 R6 / R8 / D5 / D6:** "in a single engine airplane" is missing. v2 didn't have it either. It doesn't gate: these are flights by definition (no device reading), the pathway title and the chip set the class, and the R7/D4 fix covers the one device-prone item.
- **N3, P19 I5:** "certain … military check pilots" dropped v2's "for service members". (d)(3)(ii) applies only when the person tested is a U.S. Armed Forces member, and the company route needs both pilots to be employees of that operator. It doesn't gate, because "certain" hedges it and the highlight shows the condition. Suggested: "certain company or military check pilots (for their own pilots)".
- **N4, P01 E2:** says nothing about who signs. (n) says "by an authorized instructor who gave the training", and PG-017 asks "who has to renew it?". This gap isn't from the trim (v4 had it too), and the title says a CFI gives it. Suggested: "…endorsement from an instructor who gave the training…", matching E3.
- **N5, P12 D11:** "a known condition" is narrower than "knows or has reason to know" (61.53(a)(1), (b)). This was in v2 too.
- **N6, P28 RA2:** "60 credits" / "30 credits" are aviation coursework credits recognized by the Administrator (61.160(b)(2), (c)(2)). This doesn't gate, because the 30/60 split only makes sense for aviation credits. Suggested: "60 aviation credits" when the Part 141 view has room (it is at 150 after RS2-P28-1).
- **N7, P24 D0 / L1:** "an instrument rating" doesn't say "airplane" (App. D 2(b)(1) "appropriate to the aircraft category"; 61.133(b)(1) "same category and class"). This was in v2 too, and it's moot for the "Private + IR" airplane audience.
- **N8, documentation:**
  - RESPONSE.md says the "PG-001 (P26) expected graph [is] regenerated", but `21131c8` changed only the version header. That is all that was needed, since the cite lists are unchanged.
  - PATHWAY-GOLD.md says the snapshot test compares span texts "in the JSON", but no span-text snapshot exists in the repo or in `pathway_gold.json`. Either add one or reword that sentence.

**Routing questions** are unchanged since RS-A and RS-B read them all. The app doesn't display them.

## 5. Mechanics (all run on 2026-12-23)

| Check | Result |
|---|---|
| `pipeline/pathways.py check` (app `origin/wip/m2a` @ `21131c8`) against pack 14 | **0 errors**, 14 pathways, 702 spans, exit 0. After signing P01, the only warnings are "check.at missing" on P12, P19, P24, P26 and P28. |
| My exact-substring checker (reads `block`/`tbl` directly, no pipeline code) | **512/512 spans pass** in all 14 files (346/346 in the six pathways plus their embedded P04, P10 and P18). Every span is an exact substring of a block or table cell with that path, unique or with a valid `occurrence`, and 3–60 words. Every cite has 1–3 spans, every key is `active`, and no cite is over the 60% cap. **Mutation test:** a one-word change to the new P01 E3 span is caught. |
| Part 61 and Part 141 views (my own Python port of `AnswerLayout` from `Pathway.swift`, plus my own graph and number-grounding code) | Every view is valid: acyclic, connected, every `anyOf` has ≥ 2 members, no alternative appears in an edge, every summary and label number is grounded in that view's own and ancestor spans, and every `startAt` id is present. P01 12/12 and P12 15/10 (nodes/edges; single view). P19 7/6 (single view). P24 16/15 (Part 61), 14/13 (Part 141). P26 61/98 and 61/99. P28 12/15 and 13/17. **Mutation test:** an ungrounded "4" and a dropped grounding cite are caught. |
| Composed summary words | P01 150, P12 150, P19 150, P24 150/141, P28 123/149, P26 76/76. These match RESPONSE.md, and all are ≤ 150. |
| Gold set (`PATHWAY-GOLD.md` @ `21131c8`) | All 6 expected graphs match the compiled files: title, version, node count, ids and order, kinds, basis tags, `optional`, cite lists, `anyOf` and flags. All 36 positive rows for these pathways (dev and held-out) have their must-cites shown, with the start chip and basis applied by the app's trim and `hasPrefix` rule (`PathwayTests.goldStartChipsTrimToTheMustCites`). The must-not-cites of PG-004, PG-006 and PG-072 are trimmed. `extract_pathway_gold.py` regenerates an identical fixture. **Mutation test:** a wrong must-not-cite and a dropped cite are both caught. |

### Fixes verified (scratch copy with RS2-P12-1, P19-1, P24-1 and P28-1 applied)
- `pathways.py check` gives **0 errors** and 702 spans.
- My span checker: **512/512**.
- Every view is valid and grounded.
- P26's embedded P24 still matches P24 node for node, and the edges into `A` are unchanged.
- Gold: all 6 expected graphs and all 36 must-cite rows still match.
- Words: P12 150, P19 150, P24 150/144, P28 124/150, P26 76.

**After the fixes:**
- **Versions:** P12 v5, P19 v5, P24 v5, P28 v6 and P26 v6 (P26 because it embeds P24). Clear their check blocks.
- **Gold:** on `wip/m2a`, only the version headers of those five expected graphs change. Cite lists, must-cites and questions stay the same.
- **Re-check:** only P12 D1/D9, P19 I1b/I6, P24 R4b/R5c/R6/R7/D4/D5 (and the same nodes inside P26), P28 RA, and the mechanics.

## Scripts
I ran my own scripts from a private scratchpad folder (not committed):
- a node dump with full paragraphs;
- a summary diff against the signed state;
- an exact-substring span and coverage checker;
- an `AnswerLayout` port with a view, grounding and word-count checker;
- a P26 structure and embedding comparator;
- a gold expected-graph and must-cite comparator;
- a fix-apply script for the scratch copy.

Each checker was mutation-tested.

---

# Re-sign 3: the re-sign 2 fixes (P12 v5, P19 v5, P24 v5, P26 v6, P28 v6)

- **QA:** studio QA (qa-engineer agent). I didn't write, review or revise these pathways.
- **Date:** 2026-12-23. **Pack:** 14, read-only (MD5 `55528d80…` before and after).
- **Inputs:**
  - `content/pathways-m2a` @ `7d742ae`, pulled, in my own detached worktree (now removed).
  - App `origin/wip/m2a` @ `e0b85e6`, in a temporary detached worktree (now removed).
  - The "Re-sign 2 fixes" section of RESPONSE.md. The Lead raised the summary cap to **200 words per view**.
- **Diff check:** `16d2bcb..7d742ae` changes exactly the nine summaries listed in RESPONSE.md, plus versions, review strings and RESPONSE.md. No span, cite, label, edge, flag or `startAt` changed. My room-making edits weren't applied, which is fine under the 200-word cap.

## Verdicts

| Pathway | Verdict | Check block |
|---|---|---|
| P12 v5 | **PASS** | filled |
| P19 v5 | **FAIL** (RS3-P19-1) | left empty |
| P24 v5 | **PASS** | filled |
| P26 v6 | **PASS** | filled |
| P28 v6 | **PASS** | filled |

- The filled blocks read `{"by": "studio QA", "at": "2026-12-23", "packVersion": 14, "cfiReviewed": false}`, 3 lines per file. Nothing else changed.
- **13 of the 14 pathways now carry a check block. P19 is the only one without.**

## The nine nodes

| Node | New text (key part) | Result |
|---|---|---|
| P12 D9 | "a State-licensed physician exam every 48 calendar months" | Correct. 61.23(c)(3)(i)(D). The course still says "24 calendar months" ((C)) and the medical "after July 14, 2006" ((B)). No qualifier dropped. |
| P19 I6 | "or in simulated instrument flight with dual controls and a safety pilot…" | Correct. 91.109(c) intro, (c)(1)(i), (2) and (3). It now reads cleanly against I1's "actual or simulated". |
| P19 I5 | "…certain company check pilots, military check pilots for service members, or others the FAA approves" | **FAIL.** "U.S." is missing on both sides; see RS3-P19-1. |
| P24 R7 | "3 hours of dual test prep in a single-engine airplane within 2 calendar months" | Correct. 61.129(a)(3)(v). |
| P24 D4 | "…and 3 hours prep in a single-engine airplane within 60 days before the test" | Correct. App. D 4(b)(1)(v). |
| P24 R8 | "10 hours solo, or performing PIC duties with an authorized instructor on board, including…" | Correct. 61.129(a)(4). This applies note N1. |
| P24 D6 | Same wording, Part 141 | Correct. App. D 5(a). This applies note N1. |
| P28 RA | "U.S. military pilots at 750 hours" | Correct. 61.160(a). |
| P26 | No change to its own text; it embeds P24 v5 | All 24 S24 nodes are identical to compiled P24 v5, including span texts. |

### RS3-P19-1 (MAJOR; introduced by the N3 edit): I5 "military check pilots for service members" leaves out "U.S."
- **The rule:** 61.57(d)(3)(ii): "A person authorized by the **U.S.** Armed Forces to conduct instrument flight tests, provided the person being tested is a member of the **U.S.** Armed Forces".
- **What changed:** v4 said "certain company or military check pilots", and "certain" hedged both groups. The N3 edit pulled the military group out of the hedge and made it an unqualified statement. The company group is still hedged ("certain company check pilots"), so that part stays fine.
- **The misreading:** a foreign service member with an FAA instrument rating reads I5 as allowing an IPC from their own air force's check pilot. The rule prohibits that.
- **Why it gates:** RS2-P28-1 failed for the same omission.

**Fix (summary only; P19 goes from 155 to 157 words):**
```json
"summary": "Given by an examiner, an authorized instructor, certain company check pilots, U.S. military check pilots for U.S. service members, or others the FAA approves."
```
- Verified on a scratch copy: `pathways.py check` 0 errors / 702 spans; my span checker 25/25 for P19; the view is valid and grounded; the P19 gold graph and its 6 must-cite rows match.
- The (d)(3)(ii) highlight `provided the person being tested is a member of the U.S. Armed Forces` already shows the condition. No span or cite change is needed.
- **Re-check after the fix:** only P19 I5 and the mechanics.

## Composed summaries, read whole

**P12, 155 words: no interaction problems.**
- D9 now names the physician.
- D8, D9b and D9 read in order as BasicMed's eligibility, exclusions and periodic requirements.

**P19, 155 words: no interaction problems apart from I5.**
- I1 "actual or simulated" and I6 "simulated instrument flight … safety pilot" no longer combine into an actual-IMC catch-up.
- I2 (devices count for currency) and I4 (FFS/FTD only for the IPC) stay distinct.

**P24, 157 words (Part 61) and 148 (Part 141): no gating interactions.**
- R5, R7 and D4 now name the single-engine airplane where the rule does.
- **Note N2, still non-gating:** R6, R8, D5 and D6 still don't say "in a single engine airplane" (61.129(a)(3)(iii), (iv) and (a)(4); App. D 4(b)(1)(iii), (iv) and 5(a)).
  - Next to R5 and R7, which now name the airplane, the omission stands out more.
  - It isn't a device reading (these are flights), and the pathway's title sets the class.
  - Now that the cap is 200, add "in a single-engine airplane" to these four in the next revision.

**P28, 124 words (Part 61) and 150 (Part 141): correct.**
- RA ("U.S. military pilots") and RA2 ("authorized school") together make both restricted-ATP routes state their eligibility conditions.

**P26, 76 words in each view: the headline summary is unchanged and correct.**

**Notes still open** (from re-sign 2, all non-gating):
- N2 (above).
- N4, P01 E2 "who".
- N5, P12 D11 "has reason to know".
- N6, P28 RA2 "aviation credits", which now fits under the 200 cap.
- N7, P24 D0 / L1 category.
- **N8 is resolved:** the RESPONSE.md and PATHWAY-GOLD.md wording is corrected.

## Mechanics (2026-12-23)

| Check | Result |
|---|---|
| `pipeline/pathways.py check` (app `origin/wip/m2a` @ `e0b85e6`) against pack 14 | **0 errors**, 14 pathways, 702 spans, exit 0. After signing, the only warning is "check.at missing" on P19. |
| My exact-substring checker (no pipeline code) | **512/512 spans pass** in all 14 files: exact, unique or valid `occurrence`, 3–60 words, 1–3 spans per cite, `active` keys, no cite over the 60% cap. Mutation test (a one-letter change to the R8 span) caught. |
| Part 61 and Part 141 views (own `AnswerLayout` port, graph and grounding checks) | All valid and grounded; every `startAt` id is present. Nodes/edges: P12 15/10; P19 7/6; P24 16/15 and 14/13; P26 61/98 and 61/99; P28 12/15 and 13/17. Mutation test (an ungrounded "36" in D9) caught. |
| Composed words (cap 200) | P12 155, P19 155, P24 157/148, P28 124/150, P26 76/76. These match RESPONSE.md. |
| P26 graph | Edges into `A`: only `S24/M0 → A`, and `A`'s only predecessor is S24/M0 in both views. Out of `A`: the 10 S04 roots. `S04/O1` is `optional: true`, with edges `S04/M0 → S04/O1 → S04/L4`. The 24 embedded S24 nodes match P24 v5 exactly. |
| Gold set (`PATHWAY-GOLD.md` @ `e0b85e6`) | The expected graphs for P01, P12, P19, P24, P26 and P28 match: version headers (v6, v5, v5, v5, v6, v6), node counts, ids and order, kinds, basis tags, `optional`, cites, `anyOf` and flags. All 36 positive rows have their must-cites shown, with chip and basis applied. The must-not-cites of PG-004, PG-006 and PG-072 are trimmed. `extract_pathway_gold.py` regenerates an identical fixture. |

---

# Re-sign 4: P19 v6 (content `234eac6`)

- **QA:** studio QA (qa-engineer agent). **Date:** 2026-12-23. **Pack:** 14, read-only (MD5 `55528d80…` unchanged).
- **Inputs:** `content/pathways-m2a` @ `234eac6`, pulled. Gold and pipeline from app `origin/wip/m2a` @ `ba8db2d`. Both were in temporary detached worktrees, now removed.
- **Diff check:** `17cb36a..234eac6` changes only P19's `I5` summary (the exact RS3-P19-1 text), its `version` (6) and its review string, plus RESPONSE.md. No span, cite, label, edge or flag changed.

**Verdict: P19 v6 PASS, signed.** The check block now reads `{"by": "studio QA", "at": "2026-12-23", "packVersion": 14, "cfiReviewed": false}`.

- **I5 is correct against 61.57(d)(3).** It names five groups:
  - (i) an examiner;
  - (iv) an authorized instructor;
  - (iii) "certain company check pilots", where "certain" hedges the authorized-operator and both-employees conditions;
  - (ii) "U.S. military check pilots for U.S. service members", which states both U.S. conditions;
  - (v) "others the FAA approves".
  
  No qualifier is dropped.
- **The composed P19 summary (157 words, cap 200) reads correctly in order:**
  - I1: currency, "actual or simulated".
  - I1b: tracking.
  - I2: devices count for currency.
  - I3: only an IPC after six more months.
  - I4: IPC only in a category-appropriate aircraft, FFS or FTD.
  - I5: who may give the IPC.
  - I6: no IFR as PIC once lapsed; catch up in a device or in simulated instrument flight with a qualified safety pilot.
  
  No sentence contradicts or widens another.
- **Mechanics:**
  - `pipeline/pathways.py check` (`ba8db2d`): **0 errors**, 14 pathways, 702 spans, exit 0. After signing, no "check.at missing" warning remains.
  - My exact-substring span checker: **512/512** in all 14 files. A mutation of the I5 (d)(3)(ii) span is caught.
  - P19 graph: 7 nodes, 6 edges, acyclic, connected; every summary and label number is grounded.
  - Gold: the P19 expected graph (v6, 7 nodes, cites, flags) matches; the 6 P19 rows (PG-061 to PG-066) have their must-cites; `extract_pathway_gold.py` regenerates an identical fixture. All 14 gold version headers match the files.

**Check blocks: all 14 pathways now carry one** (P01, P02, P03, P04, P10, P12, P13, P18, P19, P24, P26, P27, P28, P29). The non-gating notes N2 and N4–N7 remain for the next content revision.
