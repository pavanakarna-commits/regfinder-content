# Stage 2 review E: P11, P07 and P09

- **Checked:** `ed6b8ac` on `wip/zero-to-hero`, against `main` at `743087b`.
- **Regulation text:** published pack 22. The corpus hash matches the release manifest. All 25 sections used here are the same in pack 21.
- **Scope:** every changed label, summary, highlight and note against the whole cited section, then each full chart once, including the joined summary.

**Independence:** I proposed the P07 `LP` night sentence myself (X-19 in `qa/cross-D.md`), so I'm not an independent reader of it. It fails below. All replacement text here is mine and needs another reviewer's approval.

## Verdicts

| Chart at `ed6b8ac` | Verdict | P0 | P1 | P2 | P3 |
|---|---|---|---|---|---|
| P11 v7 Private pilot privileges | **PASS** | 0 | 0 | 1 (Y-2) | 2 (Y-4, Y-5) |
| P07 v6 Flight review and IPC | **FAIL** | 0 | 1 (Y-1) | 1 (Y-3) | 0 |
| P09 v6 Student limits and solo | **PASS** | 0 | 0 | 0 | 3 (Y-6 to Y-8) |

## P1

**Y-1. P07 `LP` note: the night training and endorsement are tied to acting as pilot in command.** The new sentence says an instructor "acting as pilot in command with sport pilot privileges" needs a medical or BasicMed "as well as the night training and endorsement". The medical part is right (61.329(b), 61.23(c)(1)(vi)). The training part isn't: 61.415(n) bars an instructor with a sport pilot rating from giving any training at night without the 61.329 night experience and endorsement, whoever is pilot in command. On a night flight review where the pilot being reviewed is pilot in command, which this chart covers, the instructor would read that neither is needed. Version 5 didn't mention night training, so this is new.

**P12 `D4` at `ed6b8ac` has the same sentence.** P12 isn't in this review, but it needs the same fix.

Replace the note's last sentence ("At night, however, ... endorsement.") with:

> At night, however, an instructor acting as pilot in command with sport pilot privileges needs a medical certificate or BasicMed in any aircraft, including a glider or balloon. Whether or not they act as pilot in command, instructors with a sport pilot rating may not give training at night until they have completed the night training and endorsement in 14 CFR 61.329 for that category and class (14 CFR 61.415(n)).

## P2

**Y-2. P11 `P8`: three BasicMed conditions aren't on the card.** The label says "every BasicMed condition" and the card then lists them, but these are missing from the summary, highlights and note:
- Comply with all medical requirements or restrictions on the driver's license (61.23(c)(3)(i)(A)). P12 doesn't have it either, so "see the medical pathway" doesn't help.
- Have the completed exam checklist and course certificate available in the logbook (61.113(i)(3)).
- No transport category rotorcraft (61.113(i)(1)).

They were missing before this change too. Every other condition in 61.23(c)(3) is on the card. Insert in the note, after "before the flight.":

> Follow every medical requirement or restriction on your driver's license, and have the completed exam checklist and course certificate available in your logbook. Transport category helicopters are excluded.

Also add a highlight on 61.23 (c)(3)(i)(A): "Comply with all medical requirements or restrictions associated with his or her U.S. driver's license".

**Y-3. P07 joined summary: several sentences lose their subject.** The app joins them without labels. "Instead of the flight hour; each flight goes to traffic pattern altitude" no longer says it is only for gliders, and "If, in the same period, they met the instructor recent experience rules" no longer says it is only for instructors, or what it allows. These are in the published chart too. The labels and highlights are right. Replacements, which keep the chart at 199 words:

| Card | Summary |
|---|---|
| `F0` | "An authorized instructor gives it, such as a CFI meeting the recent experience rules, in an aircraft the pilot is rated for." |
| `F2` | "Gliders: 3 instructional flights, each to traffic pattern altitude, may replace the flight hour." |
| `F3` | "Instructors may skip the ground hour if, in that period, they met the instructor recent experience rules or reinstated through a refresher course." |
| `F5` | No summary; the label says it, and the highlight keeps the instructor's discretion |
| `F6` | "Simulators and training devices: approved training-center course only; unless the simulator is approved for landings, the takeoff and landing recency rules still apply." |
| `I1` | "An authorized instructor, an examiner, certain company or military check pilots, or others the FAA approves may give it." |
| `I2` | No summary; the label and highlight say it |
| `I3` | "Use an aircraft of the category (gliders: also a single-engine airplane) or, except for gliders, a representative simulator or flight training device." |

## P3

| No. | Card | Problem | Replacement |
|---|---|---|---|
| Y-4 | P11 `P8` summary | "Application not denied" doesn't say most recent, so any past denial can seem to bar BasicMed. Stricter than 61.23(c)(3)(iv); the new highlight is right | "BasicMed: valid U.S. driver's license, FAA medical held after July 14, 2006, course and physician exam; last medical not suspended or revoked, last special issuance not withdrawn, last application not denied. Up to 7 occupants, 12,500 pounds and 6 passengers; not above 18,000 feet MSL or 250 knots; U.S. unless authorized." |
| Y-5 | P11 `P1`, `P4` summaries | Read joined, neither says which kind of flight it covers | `P1`: "Business flights: only if incidental to that business or job and carrying no passengers or property for hire." `P4`: "Search flights: fuel, oil, airport and rental reimbursement, when an agency or search organization sanctions and directs it." |
| Y-6 | P09 `S0` note | "Extra limits ... night" understates 61.89(c)(2), which bars night flying as pilot in command. "Also need" reads as if 61.94 were added to 61.95, but 61.95(c) excludes these students | "Students seeking a sport pilot certificate may not act as pilot in command at night, and have extra limits not shown here on altitude, which aircraft, and Class B, C and D airspace and towered airports (14 CFR 61.89(c)). For that airspace and those airports, students seeking a sport or recreational certificate need the training and endorsement in 14 CFR 61.94." |
| Y-7 | P09 `S1` highlight | It stops short of the words that say either visibility below the limit bars the flight | 61.89 (a)(6): "With a flight or surface visibility of less than 3 statute miles during daylight hours or 5 statute miles at night" |
| Y-8 | P09 `S10` summary | Read joined, "Within 25 nm" doesn't say it means a flight to another airport | "Another airport within 25 nm, only to practice takeoffs and landings: route and airport training, endorsement." |

## Changed text that is right

| Card | Result |
|---|---|
| P11 `P8` highlights | Both now quote the full paragraph, including "most recently issued" and "most recent application" |
| P11 `P8` note | Matches 68.9(a), (c) and (d) and 61.23(c)(3)(i)(E); 24 and 48 calendar months are right |
| P07 `LP`, gliders and balloons | "No medical is needed to instruct in a glider or balloon" matches 61.23(b)(5) and (b)(6), and the night sentence gives the exception. The summary has no night exception, but the note does |
| P09 `S7` | Matches 61.87(o)(1) to (3): takeoffs, approaches, landings and go-arounds at night at the solo airport, night navigation near it, and a make-and-model endorsement. The 90 days date the training, as in the rule. The day solo endorsement still applies through `S6` |
| P09 `S1`, `S4` | The dropped words don't change the meaning. No card uses "flight or surface visibility" for a minimum |
| P09 `S0` note | Right to stop saying that recreational students have night and altitude limits; 61.89(c) covers only students seeking a sport certificate |

The rest of each chart matches its cited sections.

## Checks

- `ed6b8ac` compiles against pack 22 with 0 errors; 134 highlights in these three charts, 0 bad.
- With every replacement applied to a scratch copy, it still compiles with 0 errors. P09 and P11 are then at the 200-word limit, and P07 is at 199.
- Not checked: the FAA guidance and legal interpretations mentioned in notes, the pack against the current eCFR, and the app's display.

## Final read of six texts

**All six: APPROVE as written.** The texts are M2, S-2, Y-3 `F3` and Y-5 `P1` and `P4` in `qa/stage2-D.md` (`e35562b`), and S-1 in `qa/stage2-C.md` (`d1238c2`). I read each whole cited section in pack 22. No changes are proposed.

**Independence:**
- **Y-3 `F3` and Y-5:** they replace my own wording. I wrote none of the new words that were changed, but `F3` keeps most of my sentence, so I'm only partly independent there. Reviewers C and D both checked that part.
- **S-1:** its phrase "acting as pilot in command ... with sport pilot privileges" is also in my X-19 and Y-1. The rest isn't mine. The phrase caused the Y-1 error when it was applied to training; S-1 uses it only for the medical, where 61.329(b) does apply to the pilot in command.
- **M2 and S-2:** I had no part in them.

| Text | Ruling | Why |
|---|---|---|
| M2, P33 summary and 61.413(a)(6) highlight | **APPROVE** | See below |
| S-2, P12 `D9b` label | **APPROVE** | "Can bar it" is right: only the most recent medical, special issuance and application count (61.23(c)(3)(ii) to (iv)). The summary gives the "last" test and adds withdrawal |
| Y-3 `F3`, P07 summary | **APPROVE** | 61.56(f) covers a flight instructor being reviewed, and "that 24-month period" is the one in 61.56(c), named in the first joined sentence. Both routes are right: 61.197, and a refresher course under 61.199(a)(1). Reinstating by practical test isn't in (f)(2); it replaces the whole review under (d)(2)(iv) |
| Y-5 `P1`, P11 summary | **APPROVE** | Keeps both conditions in 61.113(b), joined by "and". "That work" refers to the business; the label and highlight say "business or employment" |
| Y-5 `P4`, P11 summary | **APPROVE** | Keeps all of 61.113(e): only those four costs, sanctioned and directed, by a government agency or a search organization |
| S-1, P12 `D3` note, cite and highlight | **APPROVE** | 61.329(b) has no glider or balloon exception. A pilot with a higher certificate but no rating for the aircraft must follow 61.315 (61.303(a), rows (1)(iii), (2)(iii) and (3)(iii)), and 61.315(c)(5) allows night flying only under 61.329. A pilot using a glider or balloon rating isn't using sport pilot privileges, so (b)(3) and (b)(4) still apply |

### M2: is the "only" list complete?

Yes, for airplanes, which is what the sentence covers.

| 61.413 | In the new summary |
|---|---|
| (a)(1), (2), (5): student seeking a sport certificate, sport certificate, sport privileges | "Sport pilot training" |
| (a)(3): sport instructor certificate | "Sport instructor training" |
| (a)(4): powered parachute or weight-shift-control rating | Not airplanes |
| (a)(6): flight review, operating privilege, keeping up or improving skills, all for a sport pilot | "Sport pilots' flight reviews" and "sport pilot training" |
| (a)(7), (8): practical and knowledge tests | Endorsements that go with the training |
| (a)(9): proficiency check for an added category or class | Doesn't arise for airplanes, which need a practical test instead (61.321(b), 61.419(e)) |

- **Ground training and endorsements:** 61.413(a) covers ground training, flight training and endorsements for the same list. "Training" doesn't exclude any of them, and the card's first highlight names endorsements.
- **61.415:** it limits how and in what the instructor teaches, and adds no one to the list. `K1` and `K2` carry those limits.
- **"Pay allowed":** right for each item. 61.413(d) allows pay for flight training, and a flight review includes flight training (61.56(a)). Ground training isn't acting as pilot in command, so 61.315(c)(2) doesn't bar pay for it.

### Checks

- I put the six texts on a scratch copy of `ed6b8ac`, together with Y-3's other summaries and Y-4: 35 pathways, 0 errors against pack 22.
- P33, P12, P07 and P11 are each at 200 words, the limit. The `D9b` label is 53 characters.
- I read the four joined summaries as one paragraph each. None of the new sentences changes the meaning of the ones next to it.
- `P1` and `P4` must go in together, as reviewer D says.

## Sign-off read at `4c954cc`

| Chart at `4c954cc` | Verdict |
|---|---|
| P12 v11 Which medical | **PASS** |
| P14 v9 VFR minimums and airspace entry | **PASS** |
| P33 v8 Sport pilot and sport instructor | **PASS** |

No P0, P1 or P2. This covers `4c954cc` on `wip/zero-to-hero`, read against pack 22.

### Independence: I had worked on all three before

The task says I audited none of these in the first round. That isn't right:
- **P33:** I audited it (`qa/audit-E.md`), and several of its labels, the L3 summary and most of the M0 note are my wording.
- **P12 and P14:** I cross-checked them (`qa/cross-D.md`). In P12, two sentences of the `D9c` note, the `D6` summary and parts of the `D4` note are my wording. In P14, I drafted parts of the `WX4` note.

I'm independent only on the text others wrote. For this round that is S-1 to S-5 and M2, except the phrase in S-1 noted above. My earlier wording in P33 was checked in `qa/cross-E.md`, and Y-1 was approved by reviewers C and D. Whoever signs should decide whether that is enough.

### 1. Changes since `ed6b8ac`

Only the approved texts changed. I compared each one with its source by script, and all match exactly.

| Text | Card | Source |
|---|---|---|
| S-1 note, and the 61.329(b) highlight | P12 `D3` | `d1238c2` |
| Y-1 sentences | P12 `D4` | `94a2cbf` |
| S-5 note, and the 61.23(c)(3)(i)(A) highlight | P12 `D8` | `d1238c2` |
| S-2 label | P12 `D9b` | `e35562b` |
| S-3 summary | P12 `D9b` | `d1238c2` |
| S-4 | P14 `WX4` | `d1238c2` |
| M2 summary, and the 61.413(a)(6) highlight | P33 `M2` | `e35562b` |

Otherwise only the version, the authoring history and the `pathways/notes` files differ. No edge or card order changed, and the `check` blocks are empty.

### 2. Full read

**P12: the notes on `D3`, `D4` and `G` agree.**

| Case | `D3` | `D4` | `G` |
|---|---|---|---|
| Glider or balloon, private pilot using the rating held, or instructing under it, day or night | No medical | No medical to instruct | Not fully charted |
| Pilot in command at night with sport pilot privileges, any aircraft | Medical or BasicMed, whatever the certificate | The same, for instructors | Sport pilots have other rules |
| Training at night by an instructor with a sport pilot rating | Not covered | Night training and endorsement needed, pilot in command or not | Not covered |

`D3` states the general rule and `D4` applies it to instructors. `G` sends no one the wrong way.

**Y-1 sits correctly on `D4`.** It follows the sentences on gliders, balloons and driver's licenses, so "At night, however" limits all three. The second sentence covers the instructor who isn't pilot in command, which is what this card is about.

**P14 and P33** match their cited sections. They agree with each other, and with P12, on 3 miles, night training, the endorsement, and a medical or BasicMed at night.

**Joined summaries:** all three read correctly as one paragraph, at 200 words each.

### 3. Highlights

All 254 highlights in the three charts are exact text in pack 22. Each is unique or names its occurrence. The commit compiles with 0 errors (35 pathways, 2,075 highlights).

### For a later version (all P3)

- **P12 `D9b`:** the label doesn't mention a withdrawn special issuance. The summary does.
- **P12 `D4`:** 61.415(n) and 61.23(b)(6)(i) are used in the note but not highlighted.
- **P12 joined summary:** the glider and balloon exception appears without the night limit. `D3`'s note has it.
- **P14 `WX4`:** the summary gives 5 miles for a student at night without saying that a student seeking a sport certificate can't fly at night. The note does.
- **P33 `L3`:** "no night without the endorsement" doesn't mention the medical. `E2` does.
- **P33 `K2`:** the instructor's own training for simplified flight controls (61.415(m)) and for instrument instruction in faster airplanes (61.415(h)) isn't shown.

**Not checked:** the FAA guidance quoted in notes, pack 22 against the current eCFR, and the app's display.
