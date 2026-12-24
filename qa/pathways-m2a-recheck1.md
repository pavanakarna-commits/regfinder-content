# Recheck 1: pathways v3 (P01, P02, P04, P10, P13, P18, P26, P28)

- **QA:** studio QA (qa-engineer agent). I didn't write, review or fix these pathways.
- **Date:** 2026-12-23. **Pack:** 14 (`build/pack/corpus.sqlite`, opened read-only with `mode=ro`; MD5 `55528d80…` before and after).
- **Inputs:**
  - `content/pathways-m2a` @ `fbb6610` (pulled; worked in a separate worktree, now removed);
  - `qa/pathways-m2a-QA-A.md`, `QA-B.md`, and `pathways/reviews/RESPONSE.md` "Version 3";
  - SPEC-2 §5 and `docs/PATHWAY-GOLD.md` v3 from app `origin/wip/m2a` @ `befdaae`.
- **Lead decisions applied:**
  - 1–3 spans per cite, and summaries of about 120 words or fewer;
  - minor notes on the six signed pathways (P03, P12, P19, P24, P27, P29) are deferred. I didn't touch those files.
- **Scope:**
  - Every node of all eight pathways, re-read against the full cited paragraph and its neighbours, not only the v3 changes.
  - P26 is read as compiled, so this includes the P10, P18, P24 and P04 nodes it embeds. P24 is signed and not edited here.

## Verdicts

| Pathway | Verdict | Check block |
|---|---|---|
| P01 Endorsements a CFI gives a student | **FAIL** (R1-P01-1, MAJOR) | left empty |
| P02 CFI limitations | **PASS** | filled |
| P04 Commercial to CFI, ASE | **PASS** | filled |
| P10 Zero to private, ASE | **PASS** | filled |
| P13 PIC currency | **FAIL** (R1-P13-1, MAJOR) | left empty |
| P18 Private to instrument, airplane | **PASS** | filled |
| P26 Zero to commercial SEL + MEL and CFI | **PASS** | filled |
| P28 Commercial + IR to ATP / R-ATP | **PASS** | filled |

On the six passing pathways, the check block now reads `{"by": "studio QA", "at": "2026-12-23", "packVersion": 14, "cfiReviewed": false}`. Nothing else in those files changed (3 lines per file). P26 embeds none of the failing pathways.

## 1. QA-A and QA-B FAIL issues: are the fixes correct in law?

All 11 fixes are applied word for word as QA specified (checked by diffing `fbb6610` against its parent `1d36a4e`). I judged each one again against the text:

| Issue | Where | Result |
|---|---|---|
| QA-P04-1 / QA-P02-1 | P04 L3/L9x, P02 L3/L3x | **Correct.** 61.195(c) now shows the commercial/ATP instrument training. L9x/L3x are limited to "other" training under (l). A CFI without CFII can no longer read the chart as allowing the 61.129(a)(3)(i) 10 hours. |
| QA-P04-2 / QA-P02-2 | P04 L6, P02 L8 | **Correct.** (h)(2)(iii) is tied to "After completing the flight training requirements" in (h)(2)(i)(A)/(B), which are the 200 hours, not the 24 months. The summary says exactly that. "Applicants for a pilot certificate or rating" (QA minor) matches (h)(2)(ii). |
| QA-P01-1 | P01 E5b | **Correct.** (b)(2)(i) route training both ways and the (b)(2)(ii) proficiency endorsement are now in the summary and highlighted. (b)(2)(iii), the 61.87 solo endorsement, is covered by the E2 → E4 → E5b chain. |
| QA-P10-1 | P10 B7 | **Correct.** App. B 5(a)(1): 100 nm, three points, and a straight-line leg of more than 50 nm. |
| QA-P18-1 | P18 C4 | **Correct.** App. C 4(c)(1)(i) "performed under IFR" and (ii) the 100 nm straight-line segment. |
| QA-P26-1 | P26 edge `["S24/M0","A"]` | **Correct.** See §3. |
| QA-B P13-1 | P13 N7 | **Correct.** "(and type, if a type rating is required)" matches 61.57(b)(1)(ii). |
| QA-B P28-1 | P28 RA2 | **Correct.** "At least 30 but fewer than 60" matches 61.160(d). It still depends on (b) through "otherwise satisfies the requirements of paragraph (b)", so the bachelor's degree is required. |
| QA-B P28-2 | P28 RA4 | **Correct.** The span is the full 61.167(b)(1). The summary covers Part 121 and the 91.1053(a)(2)(i) and 135.243(a)(1) operations. (b)(2) is "three or more pilots". |
| QA minors | P10 R0a flag, P10 R1d flag | **Correct.** The R0a flag matches 61.23(c)(3)(i)(B) ("At any point after July 14, 2006"). The R1d flag matches 61.110(b)(2) ("will become invalid for use"). |

## 2. Full re-read: new findings

### R1-P01-1 (MAJOR, gating): E3 night-solo endorsement has no 90-day limit
- 61.87(o)(3) requires the night-solo make-and-model endorsement "by an authorized instructor who gave the training within the 90-day period preceding the date of the flight".
- The E3 summary ("Night solo needs night training and its own make-and-model endorsement.") lists what is needed and leaves out the time limit. The highlight stops before it.
- A student, or a CFI renewing only the day-solo endorsement (E2), could read the night endorsement as permanent. 61.87(o) prohibits night solo in that case.
- This is the same kind of gap as QA-P01-1 (E5b) and QA-B P13-1: a deciding condition missing from a summary that reads as complete.

**Fix (P01 `E3`; cites unchanged, so the gold expected graph is unchanged):**
- Cite `14 CFR 61.87` `(o)(3)`: replace the span with these two:
  - `specific make and model aircraft to be flown for night solo flight`
  - `within the 90-day period preceding the date of the flight`

  Each occurs once, 12 and 10 words; coverage 123/223 = 55%.
- Summary: "Night solo needs night training at the airport where the solo will be flown, and its own make-and-model endorsement from an instructor who gave the training within the 90 days before the flight."
- The (o)(1) span is unchanged ("at the airport where the solo flight will be conducted" is in its paragraph).

### R1-P13-1 (MAJOR, gating): N6 leaves out the multi-pilot-aircraft trigger of 61.57(a)(1)
- 61.57(a)(1): "no person may act as a pilot in command of an aircraft carrying persons **or of an aircraft certificated for more than one pilot flight crewmember** unless…".
- N6 (label "Passengers: …", summary "To carry passengers, …") and the pathway title name only passengers. Nothing else in P13 covers the second trigger.
- A pilot repositioning a two-pilot jet with no passengers, without 3 takeoffs and landings in 90 days, would read the chart as allowing it. The rule prohibits it.
- QA-B listed this as a non-gating recommendation (its no. 3), "given the rest of the chart". No other node in P13 covers it, though, so it is permissive. RESPONSE.md deferred it only because it needs a new span.

**Fix (P13 `N6`; cites unchanged, so the gold expected graph is unchanged):**
- Cite `14 CFR 61.57` `(a)(1)`: add a second span `or of an aircraft certificated for more than one pilot flight crewmember`. It occurs once and is 12 words; coverage with the existing span is 143/327 = 44%.
- Label (55 characters): "Passengers or multi-pilot aircraft: 3 landings, 90 days".
- Summary: "To carry passengers, or to act as pilot in command of an aircraft certificated for more than one pilot, make 3 takeoffs and 3 landings within the preceding 90 days as the sole manipulator of the controls, in the same category and class (and type, if a type rating is required); to a full stop in a tailwheel airplane if flying one." (62 words)

**Verification of both fixes:** I applied them to a scratch copy of all 14 pathways. Results:
- `pathways.py check` (wip/m2a `befdaae`): **0 errors**, 689 spans.
- My own span checker: 53/53 spans in P01 and P13 pass.
- My view and grounding checker: OK.
- Gold expected graphs and the 12 P01/P13 must-cite rows: match.

### Recommended with the P01 revision (MINOR)
- **P01 E8:** "certify review of the areas missed on the knowledge test" is weaker than 61.39(a)(6)(iii), which requires that the applicant "Has demonstrated satisfactory knowledge of the subject areas in which the applicant was deficient". It's in the highlight, so it is not gating. Because P01 is being revised anyway, change the summary to: "Endorse the student as prepared for the practical test, with training within 2 calendar months, and certify that the student has shown satisfactory knowledge of the areas missed on the knowledge test." (Grounded; checked with the fix set above.)

### Non-gating, for the next content revision
- **P02 L3 / P04 L3:** 61.195(c) also covers instrument training for "a type rating not limited to VFR". This is not permissive, for three reasons:
  - L3x/L9x are scoped to 61.195(l) "control and maneuvering", which type-rating instrument training goes beyond.
  - P02 L5 covers the type-rating rule.
  - Nothing in the chart says this training is allowed.

  If it is added, replace the first (c) span with `issuance of an instrument rating, a type rating not limited to VFR`. It occurs once and is 12 words; coverage with the commercial/ATP span is 160/283 = 57%. Add "or a type rating not limited to VFR" to the summary.

### Read and found correct (every node)
- **P01:** E1, E2, E4, E5a, E5b, E6, E6b, E7, E9, E10, and the E2 flag. I read them against 61.87(b), (b)(2), (c), (n), (o)(1)–(3) and (p)(1)–(4); 61.93(b)(1)(i)–(v), (b)(2)(i)–(iv) and (c)(1)–(3); 61.95(a) and (b); 91.131(b)(2); 61.103(d) and (f); 61.39(a)(6)(i)–(iii); 61.195(d)(1)–(3); 61.189(b).
- **P02:** all 12 nodes and the L0 flag, against all of 61.195 (a)–(n). This includes:
  - (b) "Except as provided in paragraph (c)", and (c)(1)(i)/(ii);
  - (l)(1)/(2);
  - (h)(1), and (h)(2) with its lead-in conditions.
- **P04:** all 22 nodes and both BasicMed flags. Sources: 61.183(a)–(j); 61.23(a)(3)(ii)–(iii) and (b)(7); 61.187(a); 61.39(a)(1)(i) and (a)(6)(i); 61.191(a)–(b); 61.195; 61.189(a) and (c); App. F 3(a)(1) and 4(a)(1); 61.71(a).
- **P10:** all 23 nodes and four flags, in both views. Sources:
  - 61.83(a) and (c); 61.23(a)(3)(i) and (c)(3)(i)(B);
  - 61.87(b), (b)(2)(i), (c)(1) and (n); 61.93(c)(1) and (3);
  - 61.103(a), (d), (e), (f)(2) and (h); 61.105(a); 61.109(a)(1)–(5)(iii); 61.39(a)(1)(i);
  - App. B 3(a)(1), 4(a)(1), 4(b)(1)(i)–(iv), 4(b)(1)(ii)(A)–(B), 5(a), 5(a)(1) and 5(a)(2);
  - 61.71(a); 61.110(a)–(b).
- **P13:** N1–N5 and N7, and the N3 flag, against 61.56(a), (c)–(e) and (g) and 61.57(a)(1) and (b)(1).
- **P18:** all 14 nodes and three flags, in both views. Sources: 61.65(a)(1), (3), (4), (6)–(8), (d)(1)–(2)(ii)(C), (g)(1) (45 h in the flag), (h)(1) (behind "Generally"), (i) and (j); App. C 2, 3(a)(1), 4(a)(1), 4(b)(2)–(3) and 4(c)(1)(i)–(iv); 61.71(a).
- **P28:** all 13 nodes and the RA flag, in both views. Sources:
  - 61.153(a)(1)–(2), (d)(1), (e), (g) and (h); 61.156(a), (b) and (b)(1); 61.39(a)(1)(ii);
  - 61.159(a)(1)–(6); 61.160(a), (b)(1)–(4), (c)(1)–(4) and (d)–(g); 61.167(b)(1)–(2); 61.157(b)(3); 61.31(a)(1).
  - RA2 as `basis: "141"` is right: 61.160(b)(3) and (c)(3) require Part 141 ground and flight training.
- **P26:** `A` and its flag (61.63(c)(1)–(4): endorsement, practical test, no minimum time, no knowledge test). I also read all embedded P24 nodes again in context: nothing permissive. The P24 D4 omission is already deferred by the Lead.

## 3. Mechanics (all run on 2026-12-23)

| Check | Result |
|---|---|
| `pipeline/pathways.py check` (app `origin/wip/m2a` @ `befdaae`, temporary detached worktree, now removed) against pack 14 | **0 errors**, 14 pathways, 687 spans. After signing, the only warnings are "check.at missing" on P01 and P13. |
| My own exact-substring checker (reads `block` and `tbl` directly, no pipeline code) | **308/308 spans pass** across the 8 pathways plus P24, which P26 embeds. Every span is a byte-exact substring of a block with that `path`, unique (no `occurrence` needed), and 3–60 words. Every cite has 1–3 spans, every key is `active`, and no cite is over the 60% cap. |
| Gold set (`PATHWAY-GOLD.md` v3 @ `befdaae`) | All 8 expected graphs match the compiled files: version, node count, ids and order, kinds, basis tags, cite lists, `anyOf`, and flags. All 48 positive rows for these pathways (dev and held-out) have their must-cites visible in the stated view with the start chip applied, and their must-not-cites trimmed (PG-004, PG-006, PG-040). Every chip exists in `startAt`. I mutation-tested the comparator: a dropped cite and a wrong must-not-cite were both caught. |
| Part 61 and Part 141 views (my own view, ancestor and grounding code; the compiler's `_expand` is used only to expand sub-pathways) | Each view is acyclic and connected, every `anyOf` has ≥ 2 members, no alternative appears in an edge, every summary number is grounded in its own view's ancestors, and every `startAt` id is present: P04 20/22 nodes, P10 15/16, P18 9/8, P26 61/61, P28 12/13 (Part 61/Part 141). P01, P02 and P13 have no basis tags, so they have a single view, which is valid. |
| **P26 compiled graph** | Into `A`: `[["S24/M0","A"]]` only, in the full graph and in both views. S24/R2 and S24/L1 (the limits) are leaves and lead nowhere outside S24. The only S24 → outside edge is `S24/M0 → A`. Out of `A`: the 10 S04 roots (R1, R2b, R3–R7, R5s, F1, F2). The S18/M0 → S24 roots edges are unchanged. |

**Engineering note (not gating):** the stopgap edge works. The `_expand` exit rule ("leaves, else limits") at `befdaae` is unchanged, so any future sub-pathway whose last milestone has limits will repeat QA-P26-1 unless the sub-pathway is referenced by an explicit `/M0`-style edge. RESPONSE.md says the engineer is fixing `_expand`. When that lands, re-run the P26 compile: the result should be the same edge set.

## 4. Re-check after the fixes
Only P01 (E3, and E8 if taken) and P13 (N6) change. Re-check only those nodes and the mechanics. The gold expected graphs are unaffected, because the cites don't change.

## Scripts
I ran my own scripts from the session scratchpad (not committed): an exact-substring span checker, a gold expected-graph and must-cite comparator, a per-basis-view graph and grounding checker, and a coverage calculator.

## Addendum: P01 and P13 v4 (`43c1c8c`), re-checked 2026-12-23

| Pathway | Verdict | Check block |
|---|---|---|
| P01 v4 | **PASS** | filled |
| P13 v4 | **PASS** | filled |

- **Fixes:** the diff from `a90a7f2` to `43c1c8c` is exactly R1-P01-1 (E3), the E8 recommendation and R1-P13-1 (N6), word for word. Nothing else in the two files changed apart from `version` and `authoring.review`. All three are correct in law:
  - E3: 61.87(o)(3) is the endorsement by an instructor "who gave the training within the 90-day period preceding the date of the flight".
  - E8: 61.39(a)(6)(iii) is "Has demonstrated satisfactory knowledge…".
  - N6: 61.57(a)(1) covers aircraft "carrying persons or … certificated for more than one pilot flight crewmember".
- **Full re-read:** I re-read every node again against the cited paragraphs and their neighbours: P01 E1–E10 and the E2 flag; P13 N1–N7 and the N3 flag. Nothing permissive, no unsupported claims, and every number is in a highlight on the node or an ancestor. No basis tags, so there's a single view.
- **Mechanics:**
  - `pathways.py check` (wip/m2a `befdaae`) against pack 14: **0 errors**, 14 pathways, 689 spans. Before signing, the only warnings were "check.at missing" on P01 and P13.
  - My own span checker: 53/53 spans exact, unique and 3–60 words, 1–3 per cite, all keys active, no cite over the cap.
  - My view checker: acyclic, connected, grounded.
  - Corpus MD5 unchanged.
- **Gold set (action for the gold-doc owner, not content):**
  - `docs/PATHWAY-GOLD.md` @ `befdaae` still lists P01 and P13 as **v3**. The files are v4, and the doc says to regenerate whenever `version` changes.
  - Everything else matches: node count, ids, order, kinds, cites and flags, and all 12 P01/P13 must-cite rows.
  - Only the two version headers need bumping (and the header's v4 note). The snapshot tests (PG-001 P26, PG-002 P27) are unaffected.
- **Non-gating, next content revision (P01 E3):** E3 cites 61.87(o)(1) and (o)(3) but not (o)(2), night navigation training "in the vicinity of the airport". The v4 summary ("night training at the airport where the solo will be flown") is my recheck-1 wording, and it fits (o)(1). It doesn't say "only", so it isn't permissive.
  - **Suggested addition:** cite `14 CFR 61.87` `(o)(2)` with span `Navigation training at night in the vicinity of the airport`. It's script-checked: unique and 10 words, and the paragraph is 18 words, so it's exempt from the cap.
  - **Suggested summary:** "…needs night flight training at the airport where the solo will be flown and night navigation training near it, and its own make-and-model endorsement…".

With this, all 14 M2a pathways carry a QA check block for pack 14.
