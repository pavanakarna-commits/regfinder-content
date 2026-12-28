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
