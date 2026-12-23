# Re-sign RS-A: content revision v-next (P01, P02, P04, P10, P18, P26)

- **QA:** studio QA (qa-engineer agent). I didn't write, review or revise these pathways.
- **Date:** 2026-12-23. **Pack:** 14 (`build/pack/corpus.sqlite`, opened read-only with `mode=ro`; MD5 `55528d80…` before and after).
- **Inputs:**
  - `content/pathways-m2a` @ `9bd7b92`, pulled. I worked in my own worktree, which is now removed.
  - Diff against `75606c6`, the last signed state.
  - `pathways/reviews/RESPONSE.md`, "Content revision v-next".
  - `qa/pathways-m2a-QA-A.md`, `QA-B.md` and `recheck1.md`.
  - `pipeline/pathways.py`, `docs/PATHWAY-GOLD.md` and `Tests/Fixtures/pathway_gold.json` from app `origin/wip/m2a` @ `2d9e9de`, in a temporary detached worktree, now removed.
- **Scope:**
  - Every changed summary and every removed summary, re-read against the full cited paragraph and its neighbours. I looked first for permissive trimming: a dropped condition, exception, time limit or anchor.
  - The three new or widened spans, and P04 `O1` optional.
  - P26 read as compiled. That includes every embedded P10, P18, P24 and P04 node and its summary as the chart shows it.
  - Routing questions, checked only for wording that implies a wrong answer.

## Verdicts

| Pathway | Verdict | Check block |
|---|---|---|
| P01 v5 Endorsements a CFI gives a student | **FAIL** (RS-A-P01-1, MAJOR) | left empty |
| P02 v4 CFI limitations | **PASS** | filled |
| P04 v4 Commercial to CFI, ASE | **PASS** | filled |
| P10 v4 Zero to private, ASE | **PASS** | filled |
| P18 v4 Private to instrument, airplane | **PASS** | filled |
| P26 v4 Zero to commercial SEL + MEL and CFI | **PASS** | filled |

- On the five passing pathways, the check block now reads `{"by": "studio QA", "at": "2026-12-23", "packVersion": 14, "cfiReviewed": false}`. Nothing else changed (3 lines per file).
- **P26 depends on P24**, which another QA agent is re-signing. If P24 changes, P26's compiled chart changes too, so P26 must be re-checked.

## RS-A-P01-1 (MAJOR, gating): E3 no longer says which airport the night training must be at

- **The rule:** 61.87(o)(1) and (o)(2) require night flight training "at the airport where the solo flight will be conducted" and night navigation training "in the vicinity of the airport where the solo flight will be conducted".
- **v4 summary:** "night training at the airport where the solo will be flown".
- **v5 summary:** "Night solo: night training at the airport and navigation near it, …".
  - Trimming dropped the anchor. "The airport" now refers to nothing.
  - The (o)(1) highlight ("Flight training at night on night flying procedures") stops before the airport clause, so the chart doesn't supply it either.
- **Effect:** a student night-trained at the home field could read the chart as allowing a night solo at a different airport. 61.87(o) prohibits that. This is the "only if X" becoming unconditional case the brief warns about.

**Fix (P01 `E3`; cites unchanged, so the gold expected graph is unchanged):**
- Summary (29 words, the same as v5, so P01 stays at 150 words):
  "Night solo: night training at, and navigation near, the solo airport, and a make-and-model endorsement from an instructor who gave that training within the 90 days before the flight."
- Cite `14 CFR 61.87` `(o)(1)`: keep the existing span and add a second one:
  `at the airport where the solo flight will be conducted`
  - It occurs once in (o)(1) and is 10 words.
  - Coverage: 105 of 177 characters = 59.3%, under the 60% cap. The paragraph is 27 words, so the cap applies.
- **Verified on a scratch copy:**
  - `pathways.py check` (wip/m2a `2d9e9de`): 0 errors, 697 spans.
  - My span checker: 36/36 P01 spans pass.
  - View and grounding check: OK.
  - Gold: P01 expected graph and all 6 P01 rows still match.

Every other P01 node is correct. I re-read all of them:
- **E2:** make and model, 90 days, renewal.
- **E4:** category, make and model, a per-flight endorsement, and "repeats: below" pointing to E5b.
- **E5a:** 25 nm, training there, its own endorsement, practice-only purpose.
- **E5b:** route training both ways, proficiency endorsement, cross-country endorsement, no per-flight endorsement.
- **E6:** training in that Class B airspace, 90 days.
- **E6b:** its own endorsement, 90 days, and 91.131(b)(2) listed airports.
- **E8:** 2 calendar months, satisfactory knowledge of the deficient areas (61.39(a)(6)(iii)).
- **Removed summaries:** E1, E7, E9 and E10 are not permissive. Their labels make no completeness claim, and the conditions are in the highlights.
- **New cite:** 61.87(o)(2) is correct in law.

## Changed nodes: results (passing pathways)

**P02** (rewritten: L2, L3, L3x, L4, L6, L8g, L8; summary removed: L0, L1, L5, L7, L9)
- **L3 minor note** (61.195(c) "a type rating not limited to VFR") is correct in law. The new span is verbatim and unique.
- **L3 summary:** "needs a CFII; multiengine airplanes add rules". This matches (c)(1) and (c)(2).
- **L2:** "Outside the instrument cases below" matches (b) "Except as provided in paragraph (c)".
- **L8:** keeps all three alternatives of (h)(2), and keeps the "200 hours plus EQP" reading of (h)(2)(iii) (QA-P02-2).
- **L4, L6, L3x:** same meaning as v3.
- **Removed summaries:** each label states the rule. The rules are 8 h per 24 h, type rating, two pilot stations and no self-endorsement, and the highlights carry the detail.

**P04** (11 rewritten, 11 summaries removed)
- **O1** is `"optional": true`. That is correct in law: the CFI-ASE path doesn't require a multiengine instructor rating. Its summary matches 61.191(a)–(b).
- **L3:** same note as P02, correct.
- **R2:** "a medical is needed only when acting as PIC or required crew" matches 61.23(a)(3)(ii) and (b)(7).
- **R4:** "within 24 calendar months before the practical test" counts the same as 61.39(a)(1)(i).
- **R5s:** keeps the spin-retest exception.
- **F2:** keeps "knowledge tests still apply" and the 60 days after graduation.
- **L4:** dropped "toward a certificate or rating". That makes it broader, which is the restrictive direction.
- **R3:** with its summary removed, the label ("endorsement + test") reads as always requiring the test. That's restrictive, and the "unless the applicant" exemption is highlighted.

**P10** (rewritten: M0, R0a–R0d, R1b–R1f, R1h, R1i, B1, B3–B7; removed: R1a, R1g, B2, B8; M1 unchanged)
- All numbers, conditions and bases are kept.
- **R1b:** "the pass counts for 24 calendar months" gives the same window as 61.39(a)(1)(i).
- **B7:** keeps the more-than-50-nm straight-line leg (QA-P10-1).
- **B4:** keeps "within 60 days of graduating".

**P18** (rewritten: M0, R2–R5, R5b, R7, C0–C4; removed: R1, R6)
- **C4:** keeps "under IFR" and the 100 nm straight-line leg (QA-P18-1).
- **R5 / R5b:** keep 2 calendar months, 250 nm along airways or ATC routing, instructor, filed IFR, an approach at each airport and 3 kinds of approaches.
- **R7:** keeps the "Generally" hedge for (h)(1).

**P26** (questions only; compiled chart changes come from the embedded pathways)
- **Edges into `A`:** only `[["S24/M0","A"]]`, in the full graph and in both views.
  - The only S24 → outside edge is `S24/M0 → A`.
  - Out of `A`: the 10 S04 roots.
  - S10/M1 → S18 roots and S18/M0 → S24 roots are unchanged.
- **`S04/O1`:** compiles with `"optional": true`. Its edges are `S04/M0 → S04/O1 → S04/L4`.
- **Headline summary:** 76 words. It reads correctly and adds no claim.
- **Embedded P24:** I read every changed P24 node as P26 shows it (R2t, R2, R4, R4b, R5, R5c, R6–R8, R8n, L1, D0, D1, D3–D7, plus the removed R1, R3, R3g, R9, D2). Nothing is permissive.
  - The D4 minor note (App. D 4(b)(1)(i): "Five hours of the 10 hours … single engine airplane") is correct in law.
  - D6 has no 300 nm total because App. D 5(a)(2) has none. The Hawaii 150 nm alternative is left out, which is the restrictive direction.

## Routing questions
I read all of them: P01 18, P02 17, P04 19, P10 17, P18 16, P26 20.
- None implies a wrong answer, and each one's premise is correct. Examples:
  - "student solo endorsement 90 days make and model";
  - "MEI 5 hours PIC in make and model rule";
  - "CFI initial requirements, 15 hours PIC in category and class";
  - "IR requirements 50 hours cross country PIC and 40 hours instrument";
  - "private pilot solo cross country requirements 150 nm" (Part 61, correct);
  - "can I do the instrument rating at the same time as my private" (yes, 61.65(a)(1)).
- "24 months and 200 hours rule for training CFI applicants" names one of the three (h)(2) alternatives by its common name. It's a question, not a claim, and the chart shows all three.
- The app doesn't display the questions; they are routing vectors only.

## Non-gating (for the next content revision)
1. **P10 B3:** "3 hours of test prep within 60 days." dropped "of the test". The label has always read the same way, and the span shows "within 60 days preceding the date of the test".
   - Suggested: "3 hours of prep within 60 days before the test." (+2 words, so the Part 141 view is 150).
   - P24 D4 "3 hours prep within 60 days" has the same pattern. That's for the P24 re-sign.
2. **P02 L8g / L8:** "needs 24 calendar months" dropped "as an instructor". The highlights read "has held that certificate" and "Have held a flight instructor certificate", so this is not permissive.
3. **P04 L2:** with the summary removed, the label "teach only in category/class on the CFI" omits the (b)(2) pilot-certificate rating. In practice this is moot, because 61.183(c)(1) requires that rating to get the CFI rating, and (b)(2) is highlighted in full.
   - Optional label: "Limit: category/class on both certificates".
4. **RESPONSE.md, P26 row:** it lists the S10/M1 and S24/M0 headline summaries as changed. Both are unchanged from `75606c6`. The real changes are S10/M0, S18/M0, S04/M0 and S04/O1. This is a documentation slip only.

## Mechanics (all run on 2026-12-23)

| Check | Result |
|---|---|
| `pipeline/pathways.py check` (app `origin/wip/m2a` @ `2d9e9de`) against pack 14 | **0 errors**, 14 pathways, 696 spans, both before and after signing. After signing, the only warnings are "check.at missing" on P01, P12, P13, P19, P24, P28 and P29. |
| Structural diff against `75606c6` | Only summaries, questions, `version`, `authoring.review` and `check` changed, except: P01 E3 (+(o)(2) cite), P02/P04 L3 (wider (c) span), P04 O1 `optional`, P24 D4 (+span). This matches RESPONSE.md exactly. No label, edge, `startAt` or flag changed. |
| My own exact-substring checker (reads `block`/`tbl` directly, no pipeline code) | **253/253 spans pass** across P01, P02, P04, P10, P18, P24 (embedded) and P26. Every span is an exact substring of a block with that path, unique, and 3–60 words. Every cite has 1–3 spans, every key is `active`, and no cite is over the 60% cap. Mutation test: an altered span is caught. |
| Part 61 and Part 141 views (my own view and grounding code, on the compiled graphs) | Each view is acyclic and connected, every `anyOf` has ≥ 2 members, no alternative appears in an edge, every summary number is grounded in that view's ancestors, and every `startAt` id is present. Node counts (Part 61/Part 141): P04 20/22, P10 15/16, P18 9/8, P26 61/61. P01 and P02 have a single view (12 nodes each). Mutation test: an ungrounded "60" is caught. |
| Summary length (per view, summed node sentences) | P01 150, P02 150, P04 126/149, P10 148/148, P18 108/102, P26 76 (headline sentences). All are ≤ 150. |
| Gold set (`PATHWAY-GOLD.md` @ `2d9e9de`) | All 6 expected graphs match the compiled files: version, node count, ids and order, kinds, basis tags, `optional`, cite lists and flags. All 36 positive rows for these pathways (dev and held-out) have their must-cites visible in the stated view, with the start chip applied using the app's trim rule (`Pathway.swift`). Their must-not-cites are trimmed (PG-004, PG-006, PG-040). Mutation tests: a dropped cite and a wrong must-not-cite are both caught. `extract_pathway_gold.py` regenerates an identical `pathway_gold.json`. |

## Re-check after the fix
Only P01 E3 changes (the summary and one added span). Re-check that node and the mechanics; the gold expected graph is unaffected.

## Scripts
I ran my own scripts from the session scratchpad (not committed): a node dump with the full paragraphs, an exact-substring span checker, a per-view graph and grounding checker, a gold expected-graph and must-cite comparator, and a summary word counter.
