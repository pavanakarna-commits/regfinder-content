# Zero to hero review B: P26, P24, and the changed notes in P18 and P01

- **QA:** studio QA (qa-engineer agent). I didn't write or edit any of this content.
- **Date:** 2026-12-28. **Content:** `wip/zero-to-hero` @ `f34733c`, compared with `main` @ `8d86354`. **Pack:** 21 (eCFR up to date as of 12/22/2026), opened read-only.
- **Scope:** every card in P24, P26's own cards and summary, how the embedded P10, P18, P24 and P04 fit together in P26, and the changed notes in P18 and P01. Card text in P10 and P04 belongs to review A.
- **Method:** I read each cited section in full, not only the highlight. I checked all 167 highlights with my own substring checker (all exact and unique) and ran `pipeline/pathways.py check` (0 errors). I walked P26 from all six start points in both training views, using a Python port of the app's trimming logic. I compared the AC reference with a PDF downloaded today.
- `check` blocks are untouched. No build, simulator or old-build script was run.

## Sign-off

| Pathway | Decision | Reason |
|---|---|---|
| P26 v7 | **FAIL** | B-1, B-2, and B-3 through P24 |
| P24 v7 | **FAIL** | B-3 |
| P18 v6 | **FAIL**, one missing card | The changed note is correct. B-2 needs a card that isn't there yet |
| P01 v7 | **PASS** for the changed note | It matches AC 61-65K A.4. Don't fill the check block until 61.87(n) is ruled on (B-11) |

P1 findings block sign-off. P2 findings should go in the same edit. P3 findings are optional.

## Findings

No P0. Appendix A has the exact replacement for every finding marked "App. A". I applied them together to a scratch copy: **0 compiler errors in both views, no label over 60 characters, P26 summary 199 words (cap 200).**

### P1

**B-1. P26 `A`: "no minimum training time" is wrong for a Part 141 course.** The sentence appears in both views. It is right for Part 61 (61.63(c)(3): "the specified training time requirements prescribed by this part"). A Part 141 add-on course for a commercial multiengine class rating "requires 10 hours of training" (Part 141 App. I, Section 4(k)(2), the class-only course) and "a 15-hour ground training course" (Section 3(c)). A school can get a shorter course approved under 141.55(d) or (e), so these are the standard minimums, not absolute ones. `main` has the same error. **Fix (App. A):** "no Part 61 minimum training time", plus a new Part 141 card `A2`. *Corrected 2026-12-28: this first cited Section 4(b)(2), 55 hours, which covers an additional category and class.*

**B-2. P18 `R6` and P26 `A`: the 61.39(a)(6) items are missing.** Steps 5, 7 and 9 show training within 2 calendar months, readiness for the test, and the areas missed on the knowledge test. Steps 6 and 8 don't, so the route reads as if instrument and multiengine applicants don't need them. They do (rulings a and b). **Fix (App. A):** new cards P18 `R6e` and P26 `A3`.

**B-3. P24 `X1` to `X4`: the labels say "endorsement" and drop the training.** 61.31(e), (f), (g) and (i) each require logged training **and** an endorsement. X2 also drops "airplane", and X3 has no noun ("high-altitude pressurized"). The labels say "as PIC", but no highlight on the four cards says so. P08 already words these correctly. **Fix (App. A):** new labels; the "no person may act as pilot in command" text highlighted on each card; proficiency highlighted; and the exemptions themselves highlighted on X1 and X2, where the highlight now stops at "is not required if".

### P2

**B-4. P26: the "Commercial single-engine" start loses the complex endorsement.** X1 to X4 sit in step 7, which that start removes. Many twins are complex airplanes. The examiner isn't normally pilot in command on a practical test (61.47(b)), and 61.31(m)(2)(i) relieves an applicant only of "the rating limitations". So an applicant who will act as PIC of a complex twin needs the 61.31(e) endorsement, as does anyone soloing one under `A1`. **Fix (App. A):** optional card `A4`. For twins with an engine over 200 hp, copy X2 the same way.

**B-5. P26 `K3`: "If 3 calendar months or less have passed" can be read as a grace period.** It isn't one: 61.197(c) bars instructing until privileges are reinstated. **Fix (App. A):** cite 61.197(c) first; label "Only if lapsed: no instructing until reinstated".

**B-6. P26 `K2`: the 24-month highlight leaves out "issued before December 1, 2024",** the condition that makes it apply, and nothing says what expiry means. **Fix (App. A):** highlight the condition, add 61.197(e) to `K3`, and add a note citing AC 61-65K ¶30.4.

**B-7. P26 note on `A` shows a developer remark to users:** "Needs sub-pathway alternatives to chart." The app then adds "Ask an examiner or FSDO." It is on `main` too. "No knowledge test" is also stated there without its condition. **Fix (App. A):** plain replacement note.

**B-8. P26 summary never names the instrument rating.** Step 6 reads "Hold a private pilot certificate, or apply for both at once", with nothing to say what "both" means. The instructor sentence leaves out the instrument rating that 61.183(c)(2) requires. **Fix (App. A):** summaries on `S18` and `S04` in P26; P18 and P04 stay as they are.

**B-9. P24 `R6`, `R8`, `D5`, `D6`: summaries drop "in a single engine airplane"** (61.129(a)(3)(iii), (iv), (a)(4); App. D 4(b)(1)(iii), (iv), 5(a)). The 2026-12-23 re-sign accepted this and asked for it in the next revision. It matters more in P26, where the same student also flies twins. **Fix (App. A).**

**B-10. The retest rule appears only in step 5.** 61.49(a) covers any failed knowledge or practical test. From "Private" onward the route shows only the instructor spin retest, whose first item refers back to the missing 61.49(a). **Fix (App. A):** the same optional card in P18 and P24.

**B-11. P01 `E2` and `E3` read the same words differently.** `E2` says the **endorsement** is within 90 days; `E3` says the **training** is. 61.87(n) and (o)(3) use the same construction. This is on `main` and wasn't changed here. **Proposed (App. A), if review A's ruling allows:** follow the rule's word order.

### P3

- **B-12. P26 `A`:** the summary says "at that certificate level" but the highlight stops before those words; the proficiency half of the endorsement isn't highlighted. App. A.
- **B-13. AC ¶10.2 note (P18 `R2`, P24 `R3`; same text in P10 `R1b`):** the reference is correct, but the AC calls these documents "evidence" of completion, not "authorization", and requires a course "appropriate to the certificate or rating sought". App. A.
- **B-14. `R9e` label:** "last 2 months, weak areas" doesn't say what the two months or the weak areas refer to. Proposed: "Practical test endorsement: recent training, missed topics". P10 `R1k` should match. App. A.
- **B-15. P26 `K1`, `K4`, `A1`:** highlights leave out the person's name and "knowledge test or practical test" (61.189(b)), "in an aircraft for which that pilot is rated" (61.56(c)(1)), what earns the ground-training relief (61.56(f)(1)), and "appropriate to the pilot certification level" (61.31(d)(2)). App. A.
- **B-16. P24 `R3`:** the highlight stops at "authorized instructor who". Add 61.123(c)(2). App. A.
- **B-17. Notes on embedded pathways don't reach P26.** The compiler keeps only a pathway's own notes, so P26 doesn't show the AC ¶10.2, BasicMed, Alaska or 60-day notes. This isn't new, and the cards alone read stricter, not looser. For the pipeline, not this content.
- **B-18. Records appear twice:** step 9 (P04 `L7`) and step 10 (`K1`). They agree. Acceptable.
- **B-19. 61.31(h) (type-specific training) and (l) (simplified flight controls)** have no card in P24. Neither is part of the usual route. P08 covers (h); (l) isn't in any pathway.
- **B-20. PDF length:** the content notes say two start points already exceed 4 pages. The fixes add 5 cards and 35 highlights to P26's Part 61 view, and 6 and 37 to its Part 141 view. Measure before release.

## Rulings

### a. Should the 61.39(a)(6) items also appear on the instrument rating step? **Yes.**
- 61.39(a) covers "a practical test for a certificate **or rating** issued under this part".
- (a)(6) applies when an endorsement is "required by this part". 61.65(a)(6) requires one for the instrument practical test.
- None of the 61.39(f) exceptions fits: foreign licence holders with at least the privileges sought, type rating only, and certain ATP applicants.
- AC 61-65K agrees: ¶14 says "each applicant", and sample A.44 covers these items for instrument tests.
- This isn't a repeat of P18 `R5`. 61.65(d)(2)(i) requires 3 hours in an airplane within 2 calendar months before the **test**. 61.39(a)(6)(i) counts 2 calendar months before the month of **application**. A.44 says "date of the test"; use the rule's words.
- It applies in the Part 141 view too. ¶14.1: a Part 141 graduate tested by an examiner "must have the endorsements required by 14 CFR § 61.39(a)".

### b. Does "if required by this part" change how the commercial, multiengine and CFI cards should read? **No. On this route the condition is always met.**

| Step | What requires the endorsement | AC 61-65K |
|---|---|---|
| Private | 61.103(f) | ¶14 |
| Instrument | 61.65(a)(6) | A.44 |
| Commercial | 61.123(e) | A.39: "in addition to" A.1 and A.2 |
| Multiengine add-on | 61.63(c)(1) | ¶14, ¶33.1; sample A.78 doesn't mention A.1 or A.2 |
| CFI | 61.183(g), 61.187(a) | A.47: "in addition to" A.1 and A.2 |

- Keep the phrase in the highlight, because it is the rule's text. Don't write "if required" in a label: a reader could take the endorsement as optional.
- (a)(6)(iii) only has work to do when the applicant missed areas on a knowledge test. An add-on applicant who takes no knowledge test has none.
- Multiengine rests on the rule's text and ¶14, not on a sample that says so. It is the least explicit of the five.

### c. Does "Keeping it" distinguish certificates issued before and on or after December 1, 2024? **Yes on expiry, but not completely.**
- `K2`'s label is correct under 61.19(d)(1) and (2). `K`'s recent experience rule is correct for both groups, because 61.197(a) doesn't depend on the issue date.
- Missing: the highlighted condition, and the consequence for older certificates (61.19(a)(1), 61.197(e)). See B-6.
- The rule text doesn't settle whether a renewed older certificate still expires. AC 61-65K ¶30.4 does, as guidance: the instructor "will be issued a new flight instructor certificate without an expiration date". P06's notes call this unclear and should cite ¶30.4.
- By arithmetic, a certificate last issued or renewed in November 2024 expired at the end of November 2026. So a certificate that still shows a pre-December 2024 term has expired, apart from any 61.40 relief. This is my inference, not FAA text.

## The route, step by step

| Check | Result |
|---|---|
| Order | Correct in both views: before training, student certificate, first solo, solo cross-country, private, instrument, commercial, multiengine, instructor, keeping it |
| Start: Nothing | Steps 1 to 10, 97 cards in each view |
| Start: Student pilot | Steps 3 to 10. The medical card moves to step 3, as intended. No 49 CFR 1552 citation |
| Start: Private | Steps 6 to 10. No retest card (B-10) |
| Start: Private + IR | Steps 7 to 10. No 61.103, 61.109, 61.65 or 1552 citation |
| Start: Commercial single-engine | Steps 8 to 10. Complex card lost (B-4) |
| Start: Commercial SEL + MEL | Steps 9 and 10 |
| Part 141 view | Course cards appear for private, instrument, commercial and instructor, but not multiengine (B-1) |
| Repeated | Records (B-18). The medical and the practical test endorsement recur by design, one per test |
| Contradictory | Steps 6 and 8 against 5, 7 and 9 (B-2) |

## P24, card by card

"Kept" means the condition is in the label, summary or highlight. "Dropped" gives the reason it is or isn't a problem.

| Card | Conditions kept | Dropped | Result |
|---|---|---|---|
| M0 | At least 18 | English (61.123(b)); shown in P10 `M0` | OK |
| R1 | At least private | "Or meet § 61.73" (military); reads stricter | OK |
| R2t | At least third class; practical test in an aircraft | BasicMed, in its note | OK |
| R2 | At least second class; commercial privileges | "Other than a balloon or glider"; not this route | OK |
| R3g | Authorized instructor, or home study; Part 61 | Category and class; set by the title | OK |
| R3 | Instructor endorsement; pass; 24 calendar months | "Prepared for the test" not highlighted | B-16 |
| R4 | 250; 100 powered, 50 in airplanes; 100 PIC | Simulator credit (61.129(i)); reads stricter | OK |
| R4b | 50 in airplanes; 50 cross-country, 10 in airplanes | None | OK |
| R5 | 20 training; 10 instrument, view-limiting device; 5 single-engine | Task list | OK |
| R5c | 10 training; complex, turbine or TAA | TAA definition, land or sea, combinations; in the opened paragraph | OK |
| R6 | Dual; 2 hours; day and night; over 100 nm straight-line | Single-engine in the summary | B-9 |
| R7 | 3 hours; single-engine; authorized instructor; 2 calendar months | "Month of the test"; implied by "checkride prep" | OK |
| R8 | 10 hours; solo or PIC duties; authorized instructor on board; 300 nm; three points; 250 nm | Single-engine in the summary; Hawaii exception reads stricter | B-9 |
| R8n | 5 hours night VFR; 10 and 10; control tower | Traffic pattern; in the opened paragraph | OK |
| R9 | Authorized instructor; training; prepared; pass | None that matters | OK |
| R9e | "If required"; 2 calendar months before application; prepared; deficient areas | Label unclear | B-14 |
| X1 | Authorized instructor; one-time; exemption exists | Training in the label; PIC, proficiency and who is exempt not highlighted | **B-3** |
| X2 | More than 200 hp, per engine; authorized instructor; one-time | As X1; "airplane" in the label | **B-3** |
| X3 | Whichever is lower; above 25,000 ft MSL; ground and flight training; simulator option | Training in the label; PIC; the second endorsement's proficiency finding | **B-3** |
| X4 | Authorized instructor; tailwheel airplane; proficient; pre-April 15, 1991 exemption | Training in the label; PIC not highlighted | **B-3** |
| L1 | Passengers for hire; over 50 nm or at night; same category and class | None | OK |
| D0 | Instrument rating, or concurrent course with the test passed before finishing | None | OK |
| D1 | 120 training; 55 with an instructor | None | OK |
| D2 | 35 hours ground | None | OK |
| D4 | 10 instrument, 5 single-engine; 10 complex, turbine or TAA; 3 prep, single-engine, 60 days | TAA definition; in the opened paragraph | OK |
| D5 | As R6 | Single-engine | B-9 |
| D6 | As R8, one segment of 250 nm | Single-engine; Hawaii reads stricter | B-9 |
| D7 | As R8n | Traffic pattern | OK |
| D3 | Present the certificate; pass within 60 days | Knowledge and areas of operation; reads stricter | OK |
| Note R2t | BasicMed exception | None | OK |
| Note R3 | AC ¶10.2 reference correct | "Evidence" and "appropriate to" | B-13 |
| Note D3 | Marked as a reading, not the rule | None | OK |

## P26's own cards and summary

| Card | Conditions kept | Dropped | Result |
|---|---|---|---|
| S10, S24 | Labels only | None | OK |
| S18, S04 | Labels only | Step names and the instrument rating, in the summary | B-8 |
| A | Endorsement; practical test; airplane rating at that level | Part 61 only; 61.39(a)(6); level and proficiency not highlighted | **B-1, B-2**, B-12 |
| A1 | Solo only; before the rating; training; that aircraft; authorized instructor. Not called a type rating | "Appropriate to the certification level" | B-15 |
| K | Only if; one of the requirements; preceding 24 calendar months; at least 3 years (highlighted on `K1`) | None | OK |
| K1 | Solo and test endorsements; date; kind; results; 3 years | Name; which tests | B-15 |
| K2 | On or after December 1, 2024; no date; 24 calendar months | "Before December 1, 2024" not highlighted; consequence | B-6 |
| K4 | PIC; 24th calendar month; authorized instructor; 1 and 1 hour; exceptions exist | Rated aircraft; condition for the instructor relief | B-15 |
| K3 | Application; one of the requirements; 3 calendar months; refresher or practical test | No instructing meanwhile; additional-rating test and military option read stricter | B-5 |
| Note A | Alternative order | Condition on the knowledge test; developer remark | B-7 |

Every number in P26's summary is in a highlight on the same card or on one that leads to it: 16, 17, 18 (twice), 24 and 3.

## Changed notes in P18 and P01

| Note | Result |
|---|---|
| P18 `R2`: AC 61-65J to 61-65K, 10.2 | Reference correct. Wording: B-13 |
| P01 `E2`: "(AC 61-65K, dated November 14, 2025)" | Correct. A.4 is "Pre-solo flight training: 14 CFR § 61.87(c)(1) and (2)", and the cover date is 11/14/25. 61.87(c) requires the training and proficiency, not a separate endorsement |

No pathway file cites 61-65J, "61.35(a)(6)", "71.56" or "that day".

## AC 61-65K

- PDF: `https://www.faa.gov/documentLibrary/media/Advisory_Circular/AC_61-65K.pdf`, 60 pages, dated 11/14/25. SHA-256 `34c255d17ffa65c4a2454343c9ab8dfc2a9069e782ecb72a8d53d287e290b2c9`, the same as the spec records.
- **¶10.2 is the right reference.** It is titled "Home-Study Curriculum". Its first item: "A certificate of graduation from a pilot training course conducted by an FAA-certificated pilot school, appropriate to the certificate or rating sought, or a statement of accomplishment from the school certifying satisfactory completion of the ground school portion of the course."
- **What an endorsement must include** (Appendix A, page A-7, "Sample Endorsements"), word for word:

> Each endorsement must be legible and include the instructor’s signature, date of signature, certificated flight instructor (CFI) or certificated ground instructor certificate number, and flight instructor recent experience (RE) end date or certificate expiration date, as applicable. The endorsing flight instructor may optionally include their printed name.

The AC's three signature examples on the same page:

> For a flight instructor certificate without an expiration date: /s/ [date] J. J. Jones 987654321CFI RE 12-31-2026
>
> For a flight instructor certificate with an expiration date: /s/ [date] J. J. Jones 987654321CFI Exp. 01-31-2025
>
> For a ground instructor: /s/ [date] J. J. Jones 987654321

I compared these passages and ¶10.2 by eye with the rendered PDF pages (A-7 and 3). Only the line breaks and the layout of the signature examples differ.

## Not verified

- App rendering, PDF page counts and old builds. The start-point results come from a port of the app's logic, not the app.
- Whether an FAA interpretation addresses 61.39(a)(6) for add-on ratings, or the complex endorsement on a practical test. Neither is in the pack.
- 61.87(n)'s 90 days, and P10 and P04 card text (review A).
- No flight instructor has reviewed this.

## Appendix A: exact replacements

Each JSON block replaces the whole card with that id, or adds it. The summaries on `S18` and `S04` go on the existing sub-pathway entries.

**P01 `E2`** (replace)

```json
{
 "id": "E2",
 "kind": "requirement",
 "label": "Solo endorsement: make and model, 90 days",
 "summary": "Solo needs a make-and-model endorsement from an instructor who gave the training within the 90 days before the flight, renewed every 90 days.",
 "cites": [
  {
   "key": "14 CFR 61.87",
   "path": "(n)",
   "spans": [
    {
     "text": "for the specific make and model aircraft to be flown by an authorized instructor who gave the training within the 90 days preceding the date of the flight"
    }
   ]
  },
  {
   "key": "14 CFR 61.87",
   "path": "(p)(4)",
   "spans": [
    {
     "text": "updates the student's logbook every 90 days thereafter"
    }
   ]
  }
 ]
}
```

**P18 `R6e`** (new card)

```json
{
 "id": "R6e",
 "kind": "requirement",
 "label": "Practical test endorsement: recent training, missed topics",
 "cites": [
  {
   "key": "14 CFR 61.39",
   "path": "(a)(6)",
   "spans": [
    {
     "text": "Have an endorsement, if required by this part"
    }
   ]
  },
  {
   "key": "14 CFR 61.39",
   "path": "(a)(6)(i)",
   "spans": [
    {
     "text": "Has received and logged training time within 2 calendar months preceding the month of application"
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
}
```

**P18 `N6`** (new card)

```json
{
 "id": "N6",
 "kind": "requirement",
 "label": "Failed a test: more training and an endorsement to retest",
 "optional": true,
 "cites": [
  {
   "key": "14 CFR 61.49",
   "path": "(a)(1)",
   "spans": [
    {
     "text": "The necessary training from an authorized instructor who has determined that the applicant is proficient to pass the test"
    }
   ]
  },
  {
   "key": "14 CFR 61.49",
   "path": "(a)(2)",
   "spans": [
    {
     "text": "An endorsement from an authorized instructor who gave the applicant the additional training."
    }
   ]
  }
 ]
}
```

**P18 new edges:** `[["R6e", "M0"], ["N6", "M0"]]`

**P18 note on `R2`:** "For the knowledge test, FAA guidance (AC 61-65K, 10.2) accepts any one of several proofs of ground-school completion, including a graduation certificate from an FAA-certificated pilot school's course for this certificate or rating, the school's statement that its ground school was completed, or an instructor's endorsement. The knowledge test itself is still required."

**P24 `R3`** (replace)

```json
{
 "id": "R3",
 "kind": "requirement",
 "label": "Knowledge test: endorsement, test, 24 months",
 "cites": [
  {
   "key": "14 CFR 61.123",
   "path": "(c)",
   "spans": [
    {
     "text": "Receive a logbook endorsement from an authorized instructor who"
    }
   ]
  },
  {
   "key": "14 CFR 61.123",
   "path": "(c)(2)",
   "spans": [
    {
     "text": "prepared for the required knowledge test"
    }
   ]
  },
  {
   "key": "14 CFR 61.123",
   "path": "(d)",
   "spans": [
    {
     "text": "Pass the required knowledge test"
    }
   ]
  },
  {
   "key": "14 CFR 61.39",
   "path": "(a)(1)(i)",
   "spans": [
    {
     "text": "Within the 24-calendar-month period"
    }
   ]
  }
 ]
}
```

**P24 `R6`** (replace)

```json
{
 "id": "R6",
 "kind": "requirement",
 "label": "Part 61: Dual 2-hour cross-countries, day and night",
 "summary": "Dual 2-hour cross-countries in a single-engine airplane by day and night, each over 100 nm straight-line from departure.",
 "cites": [
  {
   "key": "14 CFR 61.129",
   "path": "(a)(3)(iii)",
   "spans": [
    {
     "text": "One 2-hour cross country flight in a single engine airplane"
    },
    {
     "text": "more than 100 nautical miles"
    }
   ]
  },
  {
   "key": "14 CFR 61.129",
   "path": "(a)(3)(iv)",
   "spans": [
    {
     "text": "One 2-hour cross country flight in a single engine airplane in nighttime conditions"
    }
   ]
  }
 ],
 "basis": "61"
}
```

**P24 `R8`** (replace)

```json
{
 "id": "R8",
 "kind": "requirement",
 "label": "Part 61: 10 h solo or PIC; 300 nm cross-country",
 "summary": "10 hours in a single-engine airplane, solo or performing PIC duties with an authorized instructor on board, including a 300 nm, three-point cross-country with one point at least 250 nm straight-line away.",
 "cites": [
  {
   "key": "14 CFR 61.129",
   "path": "(a)(4)",
   "spans": [
    {
     "text": "Ten hours of solo flight time in a single engine airplane or 10 hours of flight time performing the duties of pilot in command"
    },
    {
     "text": "with an authorized instructor on board"
    }
   ]
  },
  {
   "key": "14 CFR 61.129",
   "path": "(a)(4)(i)",
   "spans": [
    {
     "text": "not less than 300 nautical miles total distance, with landings at a minimum of three points"
    },
    {
     "text": "straight-line distance of at least 250 nautical miles"
    }
   ]
  }
 ],
 "basis": "61"
}
```

**P24 `R9e`** (replace)

```json
{
 "id": "R9e",
 "kind": "requirement",
 "label": "Practical test endorsement: recent training, missed topics",
 "cites": [
  {
   "key": "14 CFR 61.39",
   "path": "(a)(6)",
   "spans": [
    {
     "text": "Have an endorsement, if required by this part"
    }
   ]
  },
  {
   "key": "14 CFR 61.39",
   "path": "(a)(6)(i)",
   "spans": [
    {
     "text": "Has received and logged training time within 2 calendar months preceding the month of application"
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
}
```

**P24 `X1`** (replace)

```json
{
 "id": "X1",
 "kind": "requirement",
 "label": "Only as PIC of a complex airplane: training, endorsement",
 "cites": [
  {
   "key": "14 CFR 61.31",
   "path": "(e)(1)",
   "spans": [
    {
     "text": "no person may act as pilot in command of a complex airplane, unless the person has"
    }
   ]
  },
  {
   "key": "14 CFR 61.31",
   "path": "(e)(1)(i)",
   "spans": [
    {
     "text": "Received and logged ground and flight training from an authorized instructor in a complex airplane"
    },
    {
     "text": "found proficient in the operation and systems of the airplane"
    }
   ]
  },
  {
   "key": "14 CFR 61.31",
   "path": "(e)(1)(ii)",
   "spans": [
    {
     "text": "Received a one-time endorsement in the pilot's logbook from an authorized instructor who certifies the person is proficient to operate a complex airplane"
    }
   ]
  },
  {
   "key": "14 CFR 61.31",
   "path": "(e)(2)(i)",
   "spans": [
    {
     "text": "has logged flight time as pilot in command of a complex airplane"
    },
    {
     "text": "prior to August 4, 1997"
    }
   ]
  },
  {
   "key": "14 CFR 61.31",
   "path": "(e)(2)(ii)",
   "spans": [
    {
     "text": "satisfactorily completed a competency check under § 135.293"
    }
   ]
  }
 ],
 "optional": true
}
```

**P24 `X2`** (replace)

```json
{
 "id": "X2",
 "kind": "requirement",
 "label": "Only as PIC, an engine over 200 hp: training, endorsement",
 "cites": [
  {
   "key": "14 CFR 61.31",
   "path": "(f)(1)",
   "spans": [
    {
     "text": "no person may act as pilot in command of a high-performance airplane (an airplane with an engine of more than 200 horsepower)"
    }
   ]
  },
  {
   "key": "14 CFR 61.31",
   "path": "(f)(1)(i)",
   "spans": [
    {
     "text": "Received and logged ground and flight training from an authorized instructor in a high-performance airplane"
    },
    {
     "text": "found proficient in the operation and systems of the airplane"
    }
   ]
  },
  {
   "key": "14 CFR 61.31",
   "path": "(f)(1)(ii)",
   "spans": [
    {
     "text": "Received a one-time endorsement in the pilot's logbook from an authorized instructor who certifies the person is proficient to operate a high-performance airplane"
    }
   ]
  },
  {
   "key": "14 CFR 61.31",
   "path": "(f)(2)(i)",
   "spans": [
    {
     "text": "has logged flight time as pilot in command of a high-performance airplane"
    },
    {
     "text": "prior to August 4, 1997"
    }
   ]
  },
  {
   "key": "14 CFR 61.31",
   "path": "(f)(2)(ii)",
   "spans": [
    {
     "text": "satisfactorily completed a competency check under § 135.293"
    }
   ]
  }
 ],
 "optional": true
}
```

**P24 `X3`** (replace)

```json
{
 "id": "X3",
 "kind": "requirement",
 "label": "Pressurized over 25,000 ft, as PIC: training, endorsements",
 "cites": [
  {
   "key": "14 CFR 61.31",
   "path": "(g)(1)",
   "spans": [
    {
     "text": "no person may act as pilot in command of a pressurized aircraft (an aircraft that has a service ceiling or maximum operating altitude, whichever is lower, above 25,000 feet MSL)"
    },
    {
     "text": "received and logged ground training from an authorized instructor and obtained an endorsement"
    }
   ]
  },
  {
   "key": "14 CFR 61.31",
   "path": "(g)(2)",
   "spans": [
    {
     "text": "received and logged training from an authorized instructor in a pressurized aircraft, or in a full flight simulator or flight training device"
    },
    {
     "text": "found the person proficient in the operation of a pressurized aircraft"
    }
   ]
  },
  {
   "key": "14 CFR 61.31",
   "path": "(g)(3)",
   "spans": [
    {
     "text": "are not required if that person can document satisfactory accomplishment of any of the following in a pressurized aircraft"
    }
   ]
  }
 ],
 "optional": true
}
```

**P24 `X4`** (replace)

```json
{
 "id": "X4",
 "kind": "requirement",
 "label": "Only as PIC of a tailwheel airplane: training, endorsement",
 "cites": [
  {
   "key": "14 CFR 61.31",
   "path": "(i)(1)",
   "spans": [
    {
     "text": "no person may act as pilot in command of a tailwheel airplane unless"
    },
    {
     "text": "received and logged flight training from an authorized instructor in a tailwheel airplane"
    },
    {
     "text": "received an endorsement in the person's logbook from an authorized instructor who found the person proficient in the operation of a tailwheel airplane"
    }
   ]
  },
  {
   "key": "14 CFR 61.31",
   "path": "(i)(2)",
   "spans": [
    {
     "text": "is not required if the person logged pilot-in-command time in a tailwheel airplane before April 15, 1991"
    }
   ]
  }
 ],
 "optional": true
}
```

**P24 `D5`** (replace)

```json
{
 "id": "D5",
 "kind": "requirement",
 "label": "Part 141: 2 h dual cross-countries, day and night",
 "summary": "Dual 2-hour cross-countries in a single-engine airplane by day and night, each over 100 nm straight-line from departure.",
 "cites": [
  {
   "key": "14 CFR Part 141, Appendix D to Part 141",
   "path": "Section 4(b)(1)(iii)",
   "spans": [
    {
     "text": "flight in daytime conditions in a single engine airplane"
    },
    {
     "text": "more than 100 nautical miles"
    }
   ]
  },
  {
   "key": "14 CFR Part 141, Appendix D to Part 141",
   "path": "Section 4(b)(1)(iv)",
   "spans": [
    {
     "text": "One 2-hour cross country flight in nighttime conditions in a single engine airplane"
    }
   ]
  }
 ],
 "basis": "141"
}
```

**P24 `D6`** (replace)

```json
{
 "id": "D6",
 "kind": "requirement",
 "label": "Part 141: 10 h solo or PIC; 250 nm leg",
 "summary": "10 hours in a single-engine airplane, solo or performing PIC duties with an authorized instructor on board, including a three-point cross-country with one segment of at least 250 nm straight-line.",
 "cites": [
  {
   "key": "14 CFR Part 141, Appendix D to Part 141",
   "path": "Section 5(a)",
   "spans": [
    {
     "text": "Ten hours of solo flight time in a single engine airplane, or 10 hours of flight time while performing the duties of pilot in command"
    },
    {
     "text": "with an authorized instructor on board"
    }
   ]
  },
  {
   "key": "14 CFR Part 141, Appendix D to Part 141",
   "path": "Section 5(a)(2)",
   "spans": [
    {
     "text": "with landings at a minimum of three points, and one segment of the flight consisting of a straight-line distance of at least 250 nautical miles"
    }
   ]
  }
 ],
 "basis": "141"
}
```

**P24 `N6`** (new card)

```json
{
 "id": "N6",
 "kind": "requirement",
 "label": "Failed a test: more training and an endorsement to retest",
 "optional": true,
 "cites": [
  {
   "key": "14 CFR 61.49",
   "path": "(a)(1)",
   "spans": [
    {
     "text": "The necessary training from an authorized instructor who has determined that the applicant is proficient to pass the test"
    }
   ]
  },
  {
   "key": "14 CFR 61.49",
   "path": "(a)(2)",
   "spans": [
    {
     "text": "An endorsement from an authorized instructor who gave the applicant the additional training."
    }
   ]
  }
 ]
}
```

**P24 new edges:** `[["N6", "M0"]]`

**P24 note on `R3`:** "For the knowledge test, FAA guidance (AC 61-65K, 10.2) accepts any one of several proofs of ground-school completion, including a graduation certificate from an FAA-certificated pilot school's course for this certificate or rating, the school's statement that its ground school was completed, or an instructor's endorsement. The knowledge test itself is still required."

**P26 `S18`** (replace)

```json
{
 "id": "S18",
 "kind": "subpathway",
 "label": "Instrument rating, airplane",
 "pathway": "P18",
 "summary": "Instrument rating: hold a private pilot certificate, or apply for both at once."
}
```

**P26 `A`** (replace)

```json
{
 "id": "A",
 "kind": "milestone",
 "label": "Add multiengine as a class rating",
 "summary": "Then add multiengine as a class rating: an authorized instructor's endorsement and a practical test, with no Part 61 minimum training time, and no extra knowledge test if you hold an airplane rating at that certificate level.",
 "cites": [
  {
   "key": "14 CFR 61.63",
   "path": "(c)(1)",
   "spans": [
    {
     "text": "endorsement from an authorized instructor attesting that the person was found competent"
    },
    {
     "text": "proficient in the appropriate areas of operation"
    }
   ]
  },
  {
   "key": "14 CFR 61.63",
   "path": "(c)(2)",
   "spans": [
    {
     "text": "Must pass the practical test."
    }
   ]
  },
  {
   "key": "14 CFR 61.63",
   "path": "(c)(3)",
   "spans": [
    {
     "text": "Need not meet the specified training time requirements"
    }
   ]
  },
  {
   "key": "14 CFR 61.63",
   "path": "(c)(4)",
   "spans": [
    {
     "text": "Need not take an additional knowledge test"
    },
    {
     "text": "rating at that pilot certificate level"
    }
   ]
  }
 ]
}
```

**P26 `A2`** (new card)

```json
{
 "id": "A2",
 "kind": "requirement",
 "label": "Part 141 add-on course: 15 h ground, 10 h flight",
 "cites": [
  {
   "key": "14 CFR Part 141, Appendix I to Part 141",
   "path": "Section 3(c)",
   "spans": [
    {
     "text": "15-hour ground training course for an additional class rating"
    }
   ]
  },
  {
   "key": "14 CFR Part 141, Appendix I to Part 141",
   "path": "Section 4(k)(2)",
   "spans": [
    {
     "text": "For the commercial pilot certificate, the course requires 10 hours of training"
    }
   ]
  }
 ],
 "basis": "141"
}
```

**P26 `A3`** (new card)

```json
{
 "id": "A3",
 "kind": "requirement",
 "label": "Practical test endorsement: recent training, missed topics",
 "cites": [
  {
   "key": "14 CFR 61.39",
   "path": "(a)(6)",
   "spans": [
    {
     "text": "Have an endorsement, if required by this part"
    }
   ]
  },
  {
   "key": "14 CFR 61.39",
   "path": "(a)(6)(i)",
   "spans": [
    {
     "text": "Has received and logged training time within 2 calendar months preceding the month of application"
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
}
```

**P26 `A4`** (new card)

```json
{
 "id": "A4",
 "kind": "requirement",
 "label": "Only as PIC of a complex twin: training, endorsement",
 "optional": true,
 "cites": [
  {
   "key": "14 CFR 61.31",
   "path": "(e)(1)",
   "spans": [
    {
     "text": "no person may act as pilot in command of a complex airplane, unless the person has"
    }
   ]
  },
  {
   "key": "14 CFR 61.31",
   "path": "(e)(1)(i)",
   "spans": [
    {
     "text": "Received and logged ground and flight training from an authorized instructor in a complex airplane"
    }
   ]
  },
  {
   "key": "14 CFR 61.31",
   "path": "(e)(1)(ii)",
   "spans": [
    {
     "text": "Received a one-time endorsement in the pilot's logbook from an authorized instructor"
    }
   ]
  }
 ]
}
```

**P26 `A1`** (replace)

```json
{
 "id": "A1",
 "kind": "requirement",
 "label": "Only to solo a twin before the rating: training, endorsement",
 "cites": [
  {
   "key": "14 CFR 61.31",
   "path": "(d)(2)",
   "spans": [
    {
     "text": "received training required by this part that is appropriate to the pilot certification level"
    },
    {
     "text": "received an endorsement for solo flight in that aircraft from an authorized instructor"
    }
   ]
  }
 ],
 "optional": true
}
```

**P26 `S04`** (replace)

```json
{
 "id": "S04",
 "kind": "subpathway",
 "label": "Flight instructor, airplane single-engine",
 "pathway": "P04",
 "summary": "Flight instructor: age 18, a commercial or ATP certificate with an airplane single-engine rating, and an instrument rating or privileges."
}
```

**P26 `K1`** (replace)

```json
{
 "id": "K1",
 "kind": "requirement",
 "label": "Instructor records: solo and test endorsements, 3 years",
 "cites": [
  {
   "key": "14 CFR 61.189",
   "path": "(b)(1)",
   "spans": [
    {
     "text": "The name of each person whose logbook that instructor has endorsed for solo flight privileges, and the date of the endorsement"
    }
   ]
  },
  {
   "key": "14 CFR 61.189",
   "path": "(b)(2)",
   "spans": [
    {
     "text": "endorsed for a knowledge test or practical test"
    },
    {
     "text": "the kind of test, the date, and the results"
    }
   ]
  },
  {
   "key": "14 CFR 61.189",
   "path": "(c)",
   "spans": [
    {
     "text": "must retain the records required by this section for at least 3 years"
    }
   ]
  }
 ]
}
```

**P26 `K2`** (replace)

```json
{
 "id": "K2",
 "kind": "requirement",
 "label": "CFI certificate expires only if issued before Dec 1, 2024",
 "cites": [
  {
   "key": "14 CFR 61.19",
   "path": "(d)(1)",
   "spans": [
    {
     "text": "issued under this part on or after December 1, 2024, is issued without an expiration date"
    }
   ]
  },
  {
   "key": "14 CFR 61.19",
   "path": "(d)(2)",
   "spans": [
    {
     "text": "issued before December 1, 2024, expires 24 calendar months"
    },
    {
     "text": "issued, renewed, or reinstated"
    }
   ]
  }
 ]
}
```

**P26 `K4`** (replace)

```json
{
 "id": "K4",
 "kind": "requirement",
 "label": "Flight review to act as PIC, unless an exception applies",
 "cites": [
  {
   "key": "14 CFR 61.56",
   "path": "(c)",
   "spans": [
    {
     "text": "Except as provided in paragraphs"
    },
    {
     "text": "since the beginning of the 24th calendar month before the month in which that pilot acts as pilot in command"
    }
   ]
  },
  {
   "key": "14 CFR 61.56",
   "path": "(c)(1)",
   "spans": [
    {
     "text": "flight review given in an aircraft for which that pilot is rated by an authorized instructor"
    }
   ]
  },
  {
   "key": "14 CFR 61.56",
   "path": "(c)(2)",
   "spans": [
    {
     "text": "A logbook endorsed from an authorized instructor who gave the review"
    }
   ]
  },
  {
   "key": "14 CFR 61.56",
   "path": "(a)",
   "spans": [
    {
     "text": "a minimum of 1 hour of flight training and 1 hour of ground training"
    }
   ]
  },
  {
   "key": "14 CFR 61.56",
   "path": "(f)",
   "spans": [
    {
     "text": "A person who holds a flight instructor certificate"
    },
    {
     "text": "need not accomplish the one hour of ground training"
    }
   ]
  },
  {
   "key": "14 CFR 61.56",
   "path": "(f)(1)",
   "spans": [
    {
     "text": "Satisfactorily completed the recent experience requirements for a flight instructor certificate"
    }
   ]
  }
 ]
}
```

**P26 `K3`** (replace)

```json
{
 "id": "K3",
 "kind": "requirement",
 "label": "Only if lapsed: no instructing until reinstated",
 "cites": [
  {
   "key": "14 CFR 61.197",
   "path": "(c)",
   "spans": [
    {
     "text": "may not exercise flight instructor privileges until those privileges are reinstated"
    }
   ]
  },
  {
   "key": "14 CFR 61.197",
   "path": "(e)",
   "spans": [
    {
     "text": "fails to establish recent experience prior to the expiration of that person's flight instructor certificate"
    }
   ]
  },
  {
   "key": "14 CFR 61.199",
   "path": "(a)",
   "spans": [
    {
     "text": "may reinstate their flight instructor privileges by filing a completed and signed application with the FAA"
    },
    {
     "text": "satisfactorily completing one of the following reinstatement requirements"
    }
   ]
  },
  {
   "key": "14 CFR 61.199",
   "path": "(a)(1)",
   "spans": [
    {
     "text": "If 3 calendar months or less have passed"
    },
    {
     "text": "successfully complete an approved flight instructor refresher course"
    }
   ]
  },
  {
   "key": "14 CFR 61.199",
   "path": "(a)(2)",
   "spans": [
    {
     "text": "If more than 3 calendar months have passed"
    }
   ]
  },
  {
   "key": "14 CFR 61.199",
   "path": "(a)(2)(i)",
   "spans": [
    {
     "text": "A flight instructor certification practical test"
    },
    {
     "text": "for one of the ratings held on the flight instructor certificate"
    }
   ]
  }
 ],
 "optional": true
}
```

**P26 new edges:** `[["S24/M0", "A2"], ["A2", "A"], ["S24/M0", "A3"], ["A3", "A"], ["S24/M0", "A4"], ["A4", "A"]]`

**P26 note on `A`:** "You can also earn the commercial certificate in a multiengine airplane first. That has its own 250-hour experience requirement, including 10 hours of training in a multiengine complex or turbine-powered airplane. Single-engine is then added as a class rating, with an endorsement and a practical test."

**P26 note on `K2`:** "If an older certificate was renewed before it expired, FAA guidance (AC 61-65K, 30.4) says the FAA issues a new one without an expiration date. With or without a date, you may instruct only if you meet the 24-month recent experience rule."
