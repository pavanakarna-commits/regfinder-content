# Text fidelity: independent review of `wip/text-fidelity` at `2e779c6`

**PASS.** No wrong number, sign, unit or footnote mark found in the candidate pack (pack 23). No P0, P1 or P2. Five P3s below.

Official text was downloaded for this review on 2026-12-29, not taken from the author's copies: eCFR rendered pages and XML
(as of 2026-12-23), 18 AIM pages from faa.gov, and the annual CFR (January 1, 2026) from govinfo. The comparison scripts are
separate from the pipeline. The app's display and VoiceOver were not tested (no simulator).

## 1. The 452 changes

| Check | Result |
|---|---|
| Changes in Parts 61, 91, 135 and the AIM | all 204 match the official text |
| Changes elsewhere (a sample of 40 was asked for) | all 248 match |
| Pack 22 against the candidate, every block and cell | exactly the 452 listed places differ |
| Kind of change | only spaces, raised marks and the fraction slash; no digit, letter or sign changed |
| Links and glossary terms | 8,693 and 11,573, the same words in both packs |

91.175 now reads 1 1/4 for RVR 6,000, as in eCFR and in the annual edition.
In 49 CFR 830.5 and 830.15 the eCFR page prints the footnote at the end; the pack puts it after the paragraph, as the XML does.

### Table cells from the separate QA check (`celltext.out`)

- All 247 listed cells are right in the candidate. None to name.
- 214 had raised marks: 202 marks and 12 cells with both raised and lowered text. All are correct now.
- 33 had only lowered text (such as V50, VD, N1). The characters are right, but cells still show them at normal height (P3-4).
- The engineer's 216 cells are right too: 186 CFR cells one by one, 30 AIM cells through the AIM table check.
- Beyond both lists: 6,784 CFR cells (12 parts of Title 14) and 657 AIM cells match in text, row, column and
  merged width and height.

## 2. Meaning of the raised marks

- Exponents: 10⁻⁵ and 10⁻⁷ (91.227) and m² (91.220). The minus sign is raised with the digit in both.
- Every other raised number is a footnote mark, and each one has its note in the same section (28 sections have marks).
- Marks straight after a digit (AIM 4-1-11 "123.400¹", AIM 5-1-6 "3407/10615³") can be told from the value while shown raised.

## 3. Often-used text that did not change

- 115 often-used sections (list at the end), 6,800 numbers: no difference.
- Everything in the 14 parts and 18 AIM pages: 1,822 sections, 56,313 numbers. The only differences are the two moved footnotes
  above and five mixed fractions (121.463 twice, 121.637 twice, 93.162) plus one in Part 135 Appendix A, where eCFR's web page
  runs the digits together ("21/2"). The XML marks them as fractions and the pack is right ("2 1/2").
- Annual edition, 10 parts, sections only: 1,138 of 1,192 have the same numbers. Of the other 54, 25 are reserved, 2 (93.101
  and 93.103) are no longer in eCFR, and 27 differ by amendments, dates or notes. The pack matches today's eCFR in those 27.
- The same script run on pack 22 does report the old faults, so it can see them.

## 4. The CI gate (`pipeline/fidelity.py`)

**Would it have caught the original fault? Yes.** On pack 22 it fails with 75 findings in exactly the 44 changed sections,
91.175 included. It also fails on a changed exponent and on a changed number. It runs in the build after the pack is made and
again in `qa.py`. It shares no parsing code with the parsers.

**Can it pass when both sides are wrong? Yes, in these cases (all tried except the first):**
- The downloaded file is wrong or a page is missing. Both sides read the same file.
- Markup that both sides treat as plain: a raised letter, a raised decimal, "(1)" raised, or an unknown `<E T="…">` code.
  "10" with an unknown raised code gives "105" on both sides, and the gate passes.
- A cell in the wrong row, a wrong merged width, a wrong paragraph label, or lost raised/lowered styling.

None of these markup cases exists in today's sources: every raised text in the whole corpus is digits, 10⁻⁵, 10⁻⁷ or an ordinal
such as "th". Cell positions were checked here, for the parts above.

## 5. P33

The file did not change. Its three moved highlights, all in 61.411 row 1, cover the same words:

| Words | Pack 22 | Candidate |
|---|---|---|
| 50 hours of flight time in a single-engine airplane | 74-125 | 75-126 |
| 25 hours of cross-country time | 132-162 | 134-164 |
| 10 hours of cross-country time in a single-engine airplane | 168-226 | 171-229 |

All 2,095 highlights in the candidate, on every chart, point at exactly their own words.

## P3s (none blocks release)

1. **Gate:** fail on any raised text that isn't digits, a signed exponent or an ordinal, and on any `<E T>` code not on a known
   list. Compare table rows, columns and merged cells with the raw file too; G4 compares cells with the parser's own output.
2. **Wrapping:** "1 1/4" has an ordinary space, so a narrow column could put "1" and "1/4" on separate lines. The app could
   show a no-break space there. Check the 91.175 table at the largest text size.
3. **Vso squared:** 121.181, 121.183, 135.371 and 135.373 read "Vso2". eCFR and the annual edition both print the 2 on the line,
   so the pack is faithful, but it means Vso squared (135.373 says "the number of knots squared"). A note would help.
4. **Lowered text in table cells** is shown at normal height. No value changes.
5. **Oddities in the official text, kept as they are:** "0.22 ²" in Part 135 Appendix D (the rows around it say "0.2% ²"), and a
   stray "3" after "V50" in a note in Part 121 Appendix C.

## Sections checked for part 3

- Part 61: 3, 31, 39, 51, 55, 56, 57, 60, 65, 87, 89, 93, 95, 101, 103, 105, 107, 109, 113, 123, 129, 133, 159, 195, 303, 315
- Part 91: 103, 107, 109, 111, 113, 117, 119, 121, 123, 126, 127, 129, 130, 131, 135, 151, 153, 157, 159, 167, 169, 171, 177, 205,
  207, 209, 211, 213, 215, 225, 303, 307, 319, 327, 403, 409, 411, 413, 417, Appendix D
- Part 67: 103, 111, 113, 203, 303, 311, 313. Part 68: 3, 5, 7, 9. Part 43: 3, 7, 9, 11, 13, Appendices D, E, F
- AIM: 3-1-4, 3-2-2 to 3-2-6, 4-3-2, 4-3-3, 4-3-6, 4-3-10, 4-4-10, 4-4-12, 5-1-8, 5-2-9, 5-4-5, 5-4-7, 5-4-9, 5-4-20, 5-4-21,
  5-5-6, 6-4-2, 7-1-26, 7-1-28, 7-2-2, 7-2-3, 7-4-6, 8-1-1, 8-1-2, 8-1-5, 8-1-6
