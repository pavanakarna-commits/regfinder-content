# QA-B: content sign-off, pathways v2 (P27, P28, P29, P03, P12, P13, P19)

- **QA:** studio QA (qa-engineer agent, "QA-B"). I didn't write or review these pathways.
- **Date:** 2026-12-23. **Pack:** 14 (eCFR Title 14 as of 12/21/2026). `build/pack/corpus.sqlite` was opened read-only; its MD5 was the same before and after (`55528d80…`).
- **Inputs:** `content/pathways-m2a` @ `8fc55d1`; reviews R2 (P27–P29), R3 (P03), R4 (P12, P13, P19); `RESPONSE.md`; SPEC-2 §5 and §9 and `docs/PATHWAY-GOLD.md` v2 from app `origin/wip/m2a` @ `fa604af`.
- **Lead decisions applied:** 1–3 spans per *cite* (not per node). Summaries may run to about 120 words.

## Verdicts

| Pathway | Verdict | Check block |
|---|---|---|
| P03 CFI records and logbook signing | **PASS** | filled |
| P12 Which medical? | **PASS** | filled |
| P13 PIC currency | **FAIL** (1 issue) | left empty |
| P19 Instrument currency and the IPC | **PASS** | filled |
| P27 Military helicopter → Part 121 | **PASS** | filled |
| P28 Commercial + IR → ATP / R-ATP | **FAIL** (2 issues) | left empty |
| P29 Airline pilot qualification | **PASS** | filled |

On the passing pathways the check block reads `{"by": "studio QA", "at": "2026-12-23", "packVersion": 14, "cfiReviewed": false}`. Nothing else in those files changed. `cfiReviewed` stays `false`: no CFI has reviewed them.

## Mechanics (all 7 pathways)

| Check | Result |
|---|---|
| `pipeline/pathways.py check` (wip/m2a `fa604af`, temporary worktree), all 14 pathways, pack 14 | **0 errors**, 670 spans. The only warnings are "check.at missing" on the pathways that aren't signed yet. |
| My own exact-substring checker (it doesn't use pipeline code): substring of a block/cell with that exact `path`, unique or with a valid `occurrence`, 3–60 words, key `active` | **250/250 spans OK** (P27 79, P28 40, P29 26, P03 14, P12 51, P13 18, P19 22) |
| 61.23(d) table `occurrence` values hit the intended rows (P12 D5/D5b/D6/D6b/D7, P29 Q8) | OK. I printed the table and matched every row. |
| R4 appendix nodes and edges compared with the JSON (P12, P13, P19) | All 21 replacement nodes are identical. The edge sets are identical. |
| Gold expected graphs (`PATHWAY-GOLD.md` v2): version, node count, ids and order, kinds, basis tags, cite lists, flags | All 7 match. |
| Gold must-cite rows (PG-002/008–012, 025–030, 043–054, 061–066, 073–084) | Every must-cite is in the right view (P28 PG-075 is in the Part 141 view). The start chips exist. |
| Basis views, checked with my own script: acyclic, connected, `anyOf` ≥ 2, summary numbers grounded in the node or its ancestors, `startAt` present | Part 61 and Part 141 views are OK for all 7. P28 Part 141 view: 13 nodes, 17 edges. P28 Part 61 view: 12 nodes, 15 edges (RA2 removed). The other six are untagged, so both views are the full graph. |

## Review fixes (BLOCKER / MAJOR), checked against the law

- **P27 (R2 A–F):** all applied. A: night 100 h on M5a3. B: the 61.160(a) exclusion span on M5a. C: 500 h cross-country on M5b and M8a, plus age 23 on M8a. D: the 61.129(b) airplane minimums on M2b. E: 40/15/3 h and the 250 nm IFR cross-country on M3r. F: M8b span "…under this part;" plus 121.436(a)(2). The shortened summaries in `8fc55d1` make the same claims. Minors M-1 to M-4 and M-6 are applied. M-5 and M-7 were declined; that's acceptable, because they're implied by M4 and highlighted already. The M5a flag's claim "the FAA's 2013 explanation expected Army aviators to benefit" is supported by 78 FR 42345 as quoted in the research memo.
- **P28 (R2 B-1, M-A, M-B):** applied. RA2 is `basis: "141"`, `bases: ["61","141"]`. That's correct on the law: 61.160(b)(3)/(c)(3) make Part 141 training at the institution, or with its partner school, a condition. The (d) cite is there, and F2 has the 100 h cross-country and 25 h night inside the 250 h. **But the RA2 summary taken from R2 drops the (d) floor. See P28-1.**
- **P29 (R2 M-A):** applied (Q3 span plus 121.436(a)(2)). Minors m-1 to m-5 are applied.
- **P03 (R3 M1):** applied. The R4 spans are the description, the lesson length, and the signature plus certificate number. This also avoids the 61.51 amendment due March 1, 2027.
- **P12 (R4 P12-1 to P12-5):** applied verbatim. The D4 flag is applied, and so are minors P12-6, P12-7 and P12-8.
- **P13 (R4 P13-1 BLOCKER, P13-2):** applied. The N3 span and summary are limited to examiner, check airman and Armed Forces checks. The N3 flag says a CFI-given IPC doesn't replace the flight review. N6 has "sole manipulator". **N7 (minor P13-3, applied verbatim) lost the type condition. See P13-1.**
- **P19 (R4 P19-1, P19-2):** applied. There's a new I6 lapse limit with 61.57(c) and 91.109(c)(1)/(i). I3 is relabelled, and its span counts the months of not meeting (c). I5 now highlights the examiner and the authorized instructor.
- **RESPONSE.md deviations** that touch these pathways: the P29-m5 split into two (d) cites is fine. The declined minors (P28 m-3, the P29 150-day extension, P12-9 and -10, P13-6 and -7, P19-5) are all omissions in the restrictive direction, or acceptable scope. None lets a pilot do something prohibited.

## FAIL issues and exact fixes

I applied each fix to a scratch copy and ran `pathways.py check`: 0 errors. My span checker and view/grounding checker also pass (P28 both views, P13).

### P13-1: N7 summary drops the type-rating condition (61.57(b)(1)(ii))
The summary says "…in the same category and class." The highlighted (b)(1)(ii) span is "same category, class, and type (if a class or type rating is required)". A type-rated pilot, such as an owner of a single-pilot jet, could read this as: night landings in any airplane of the class keep them current to carry passengers at night in the type. 61.57(b)(1)(ii) prohibits that. N6 already includes the type condition; N7 lost it.
**Fix (summary only; no new numbers):**
```json
"summary": "To carry passengers from 1 hour after sunset to 1 hour before sunrise, make 3 takeoffs and 3 landings to a full stop in that same period within the preceding 90 days, as sole manipulator, in the same category and class (and type, if a type rating is required)."
```

### P28-1: RA2 summary drops the 30-credit floor of 61.160(d)
The summary says "…or 1,250 hours (associate's with 30 credits, or a bachelor's with fewer than 60)." Read literally, a bachelor's graduate with fewer than 30 aviation credits could apply at 1,250 hours. 61.160(d) requires "fewer than 60 semester credit hours but at least 30 credit hours", and RA2's own span says exactly that, so the summary claims more than its span.
**Fix (summary only; numbers 1,000 / 60 / 1,250 / 30 are in RA2's spans):**
```json
"summary": "Graduates of an authorized aviation degree program whose commercial and instrument training was part of the school's approved curriculum may apply at 1,000 hours (bachelor's with 60 credits) or 1,250 hours (associate's with at least 30 credits, or a bachelor's with at least 30 but fewer than 60)."
```

### P28-2: RA4 narrows the 61.167(b)(1) PIC bar to "airline"
The summary says "A restricted ATP may not act as airline pilot in command…". The (b)(1) span highlights only "…under part 121". 61.167(b)(1) also bars PIC under § 91.1053(a)(2)(i) (fractional ownership, multi-engine turbine) and § 135.243(a)(1) (passenger-carrying turbojet, 10 or more seats, or multi-engine commuter). An R-ATP holder could read RA4 as allowing PIC in Part 135 jet charter. This pathway is the R-ATP career route, so its readers are exactly the people who need this.
**Fix:** on cite `14 CFR 61.167` `(b)(1)`, replace the span. The paragraph is 16 words, so it's exempt from the 60 % cap. The new span is a script-checked exact substring.
```json
"spans": [{"text": "Act as pilot in command in operations conducted under part 121, § 91.1053(a)(2)(i), or § 135.243(a)(1) of this chapter, or"}]
```
and the RA4 summary:
```json
"summary": "A restricted ATP may not act as pilot in command in airline operations or in the other operations listed (certain fractional ownership and charter flights that require an ATP), or serve as second in command on three-pilot crews."
```
(The span text isn't studio text, so rule 7 doesn't apply to it. The summary has no citation-like strings.)

Re-check after the fix: only P13 N7 and P28 RA2/RA4 have changed, so only those nodes need a re-check. Gold expected graphs are unchanged, because the cites stay the same.

## Recommendations (non-gating; none permits a prohibited act given the rest of the chart)

1. **P29 Q6:** the "at least a second-class" summary doesn't mention the first-class requirement from age 60 (61.23(a)(1)(iii)). Q7 (label "…also from age 60") sits beside it, so this is acceptable. Better: add the (a)(1)(iii) cite to Q6 and "(first class from the 60th birthday)" to its summary.
2. **P12 D1:** the (a)(1)(i) span "privileges of an airline transport pilot certificate" drops "pilot-in-command". This is the same issue R2 fixed on P27 M8m and P29 Q7. Use `When exercising the pilot-in-command privileges of an airline transport pilot certificate;` (the paragraph is ≤ 25 words).
3. **P13 N6:** 61.57(a)(1) also applies to PIC of "an aircraft certificated for more than one pilot flight crewmember", even without passengers. The summary says only "to carry passengers".
4. **P19 I1:** the tasks must be flown in the category for the rating maintained (61.57(c)(1) "as appropriate, for the instrument rating privileges to be maintained"); the summary doesn't say so. **P19 I6:** the summary omits 91.109(c)(2) (safety pilot vision) and (c)(3) (dual controls).
5. **P28 MA / P27 MA:** turbojet type-rating trigger (61.31(a)(2)) isn't shown (2-word paragraph, can't be a span); "a large airplane needs a type rating" isn't wrong.
6. **P27 M3 → M4:** 61.153(d)(1) reads "commercial pilot certificate with an instrument rating", with no category. Charting instrument-airplane before the CTP is the conservative route and matches SPEC-2 §3.2 and R2. Consider a flag in v3 if an interpretation settles whether a helicopter IR suffices.

## Observations for the Lead / engineering (not pathway content)

- **Start-chip trimming vs data convention.** SPEC-2 §5.1 says a chip "trim[s] every node that is an ancestor of the chosen milestone". Every pathway (P04, P10, P18, P24, P26, P27) uses `startAt` = the *next* milestone to earn, with its requirement nodes pointing into it. A literal ancestor trim would hide the requirements still needed. For example, P27 chip "FAA commercial helicopter + IR" (M2) would remove M2b (the airplane experience), and P24 "Private + IR" would remove 61.129(a), which contradicts PG-004. The trim must keep the chosen milestone's own requirement nodes. That needs a UI test (A6.4).
- **Watch list:** 61.51 (P03 R4). The March 1, 2027 amendment (89 FR 80051) removes the CFI expiration date. The current spans avoid that text, but re-check 61.51 when a pack includes it.
- The shared checkout `build/content-repo` had another agent's uncommitted `pathways/P24.json` edits. QA-B worked in a separate worktree and committed only its own files.

## Scripts
I ran my own scripts from the session scratchpad (not committed): an exact-substring span checker, a gold expected-graph and must-cite comparator, and a per-basis-view graph and grounding checker.
