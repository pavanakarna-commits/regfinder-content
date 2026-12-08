# Retrieval gold set v0 (starter): 72 positive + 10 negative questions
Owner PRD §13 expanded. Written 2026-12-08 by the product-manager agent.
- **Corpus edition pinned:** eCFR Title 14/49 "up to date as of 2026-12-04"; AIM Basic + Changes 1–3 effective 7/9/2026; P/CG same.
- AIM numbering changes between editions (in this edition, wake turbulence is 7-4 and flight hazards are 7-6). **Every AIM expected citation must be re-validated when the 12/24/2026 Basic lands.**

## How it is scored
- **Hit = any listed expected citation appears in the top 5 results**, compared at section level for the CFR (a §61.113(c) expectation is met by any §61.113 chunk), paragraph level for the AIM (`3-1-4`), and term level for the P/CG. The paragraph in brackets is what the result highlight should land on. That is checked separately and is not part of recall.
- **Target (SPEC NFR-5):** recall@5 ≥ 90% overall and ≥ 85% per persona slice, on ≥ 200 questions before App Store submission. This v0 is the seed. Grow it with paraphrases (3 per item: a slang version, a long question, a terse keyword version) and with beta "Report search" emails.
- **Negatives:** the app must show "No strong match in your selected documents" (RES-4) on ≥ 95% of them.
- **Personas:** S = student/private applicant, I = instrument, C = commercial, F = CFI, P = certificated pilot, R = remote pilot (Part 107).
- **Style:** Q = natural question, K = keyword, A = abbreviation/slang (exercises the KW-4 synonyms).
- **Confidence:**
  - ✓ = the section heading, and where given the paragraph, was checked against the eCFR text (versioner API, 2026-12-04) or the AIM/P-CG HTML headings (7/9/2026) on 2026-12-08.
  - **?** = unsure; the reason is given in the notes. 9 items are marked ?.
- Citations are 14 CFR unless prefixed `49 CFR`, `AIM` or `P/CG`.

## Positive set
| # | P | S | Query (as a pilot would type it) | Expected (any of) | Conf. | Notes |
|---|---|---|---|---|---|---|
| G01 | S | Q | VFR cloud clearance class E below 10,000 | 91.155 [(a) table]; AIM 3-1-4 | ✓ | PRD §13. AIM TBL 3-1-4 header row is empty in the FAA HTML (fidelity risk) |
| G02 | P | Q | Can I carry passengers at night if I landed 3 times last month at dusk? | 61.57 [(b)]; 1.1 "Night" | ✓ | PRD §13. Dusk ≠ the 61.57(b) night window; both should surface |
| G03 | S | K | Required equipment day VFR | 91.205 [(b)] | ✓ | PRD §13 |
| G04 | P | Q | What do I need to do after an accident? | 49 CFR 830.5; 830.10; 830.15; 830.2 | ✓ | PRD §13 |
| G05 | I | K | fuel requirements IFR | 91.167 | **?** | PRD listed "AIM 5-1-x". No AIM paragraph on IFR fuel planning was found in the 7/9/2026 edition (only 5-5-15 Minimum Fuel Advisory), so the AIM expectation is dropped |
| G06 | I | Q | Do I need an alternate? | 91.169 [(a)(2), (b)] | ✓ | PRD §13 |
| G07 | S | K | Private pilot share expenses | 61.113 [(c)] | ✓ | PRD §13 / AI-1 |
| G08 | I | Q | Instrument currency lapsed 8 months | 61.57 [(c), (d)] | ✓ | PRD §13 |
| G09 | S | K | Light gun signals | 91.125; AIM 4-3-13 | ✓ | PRD §13 |
| G10 | F | K | Endorsement for solo cross-country | 61.93 | ✓ | PRD §13. AC 61-65 is out of the v1 corpus |
| G11 | S | A | Mode C veil requirements | 91.215 [(b)(2)]; AIM 4-1-20; AIM 3-2-3 | ✓ | PRD §13. Needs the "Mode C veil" synonym → "30 nautical miles … appendix D" |
| G12 | I | A | Lost comms IFR | 91.185; AIM 6-4-1 | ✓ | PRD §13 |
| G13 | F | Q | TSA training for foreign student | 49 CFR 1552.31; 1552.3; 1552.13 | **?** | PRD says only "Part 1552". The part is now restructured: 1552.31 = security threat assessment for flight-training candidates, 1552.13 = security awareness training. A CFI should confirm which one the question means |
| G14 | P | A | BasicMed requirements | 61.113 [(i)]; 61.23 [(c)]; Part 68 (68.3, 68.5, 68.7) | ✓ | PRD §13. Tests (i)-letter vs (i)-roman parsing |
| G15 | P | Q | How long is a third class medical good for if I'm over 40? | 61.23 [(d) table] | ✓ | |
| G16 | P | A | When is my BFR due? | 61.56 [(c)] | ✓ | "BFR" synonym → flight review |
| G17 | P | Q | Does passing a checkride count as a flight review? | 61.56 [(d)] | ✓ | |
| G18 | C | K | high performance endorsement | 61.31 [(f)] | ✓ | |
| G19 | C | K | complex airplane endorsement | 61.31 [(e)] | ✓ | |
| G20 | P | K | tailwheel endorsement | 61.31 [(i)] | ✓ | Another (i)-letter case |
| G21 | P | Q | When do I need to use oxygen? | 91.211 [(a)]; AIM 8-1-2 | ✓ | |
| G22 | P | A | bottle to throttle | 91.17 [(a)(1)] | ✓ | Synonym-only: no word overlap with the text ("8 hours after the consumption of any alcoholic beverage") |
| G23 | P | Q | How low can I fly over a town? | 91.119 [(b)] | ✓ | "town" appears in the text ("city, town, or settlement") |
| G24 | P | Q | What's the speed limit below 10,000 feet? | 91.117 [(a)] | ✓ | |
| G25 | P | Q | speed limit under a Class B shelf | 91.117 [(c)] | ✓ | "shelf" is slang for "airspace underlying a Class B airspace area" |
| G26 | S | Q | Who has the right of way when two planes are converging? | 91.113 [(d)] | ✓ | |
| G27 | S | Q | How much fuel reserve do I need for a VFR flight at night? | 91.151 [(a)(2)] | ✓ | |
| G28 | S | Q | What altitude should I cruise at heading west VFR? | 91.159 [(a)]; AIM 3-1-5 | ✓ | Numeric/direction reasoning, a known weak spot for embeddings |
| G29 | P | Q | Can I get special VFR at night? | 91.157 [(b)(4)]; AIM 4-4-6 | ✓ | Note: (b)(4), not (e) |
| G30 | S | Q | What do I need to fly into Class B? | 91.131; AIM 3-2-3 | ✓ | |
| G31 | S | Q | Can a student pilot fly solo in Class B airspace? | 61.95; 91.131 [(b)] | ✓ | |
| G32 | S | Q | Do I need to talk to ATC before entering Class C? | 91.130 [(c)]; AIM 3-2-4 | ✓ | |
| G33 | P | Q | When does the ELT battery need replacing? | 91.207 [(c)] | ✓ | |
| G34 | P | Q | How often does the ELT have to be inspected? | 91.207 [(d)] | ✓ | |
| G35 | P | Q | Does my plane need a 100-hour inspection if I give flight lessons in it? | 91.409 [(b)] | ✓ | |
| G36 | P | K | transponder check every 24 months | 91.413 | ✓ | |
| G37 | P | Q | Can I fly with an inoperative landing light and no MEL? | 91.213 [(d)] | ✓ | |
| G38 | S | A | ARROW documents required on board | 91.203 [(a)]; 91.9; 61.3 | ✓ | "ARROW" synonym |
| G39 | P | Q | Can I change my own oil? | 43.3 [(g)]; Part 43 Appendix A | ✓ | Appendix A is the preventive-maintenance list; it must be chunked |
| G40 | P | Q | How long do I have to tell the FAA I moved? | 61.60 | ✓ | 30 days |
| G41 | S | Q | How many hours do I need for a private pilot certificate? | 61.109 [(a)] | ✓ | |
| G42 | S | Q | Can a student pilot carry passengers? | 61.89 [(a)(1)] | ✓ | |
| G43 | F | Q | How many hours can a CFI instruct in one day? | 61.195 [(a)] | ✓ | 8 hours in 24 consecutive hours |
| G44 | F | Q | Does a CFI need a medical to teach? | 61.23 [(b)(7)] | ✓ | Note: (b)(7) |
| G45 | F | Q | Do flight instructor certificates still expire? | 61.197 [(a)]; 61.199 | **?** | Verified that 61.197 is now "Recent experience requirements for flight instructor certification" (24 calendar months). Whether a CFI would also expect a non-regulatory source (AC 61-65) is open |
| G46 | P | Q | Do we need parachutes to do spins with a passenger? | 91.307 [(c), (d)] | ✓ | (d) exempts spins required for a certificate when given by a CFI |
| G47 | I | Q | Can I descend below DA without the runway in sight? | 91.175 [(c)] | ✓ | |
| G48 | I | Q | alternate airport weather minimums 600-2 800-2 | 91.169 [(c)] | ✓ | Numbers-only query |
| G49 | I | Q | Do I need an IFR clearance in Class E when it's IMC? | 91.173 | ✓ | |
| G50 | I | Q | Who can be my safety pilot for simulated instrument flight? | 91.109 [(c)] | ✓ | |
| G51 | I | Q | When can I log instrument time? | 61.51 [(g)] | ✓ | |
| G52 | P | Q | What are the symptoms of hypoxia? | AIM 8-1-2 | ✓ | |
| G53 | P | Q | Landing behind a heavy jet, how do I avoid wake turbulence? | AIM 7-4-6 | ✓ | Chapter 7-4 in this edition |
| G54 | S | Q | How many clicks to turn on the runway lights? | AIM 2-1-8 | ✓ | Pilot-controlled lighting |
| G55 | I | K | holding pattern entry procedures | AIM 5-3-8 | ✓ | |
| G56 | S | Q | How do I enter the pattern at a non-towered airport? | AIM 4-3-3; AIM 4-1-9; 91.126 [(b)] | ✓ | Regulation should rank first (AI-5) |
| G57 | P | Q | What should I do if a laser hits my aircraft? | AIM 7-6-13 | ✓ | |
| G58 | R | Q | Can I fly my drone at night under Part 107? | 107.29 | ✓ | |
| G59 | R | Q | How often do remote pilots need recurrent training? | 107.65 | ✓ | Heading says "Aeronautical knowledge recency": no word overlap |
| G60 | R | Q | What's the maximum altitude for a Part 107 drone? | 107.51 [(b)] | ✓ | |
| G61 | R | Q | Does my drone need Remote ID? | AIM 11-4-4; Part 89 | ✓ | Part 89 (Remote ID) added to the corpus in M1b (DECISIONS, M1a review); any Part 89 section or AIM 11-4-4 counts |
| G62 | P | Q | Is a prop strike an accident I have to report? | 49 CFR 830.2 | ✓ | "ground damage to rotor or propeller blades" is not substantial damage |
| G63 | I | Q | What does "cleared as filed" mean? | P/CG "CLEARED AS FILED"; AIM 5-2-6 | ✓ | |
| G64 | I | K | minimum fuel definition | P/CG "MINIMUM FUEL"; AIM 5-5-15 | ✓ | |
| G65 | S | Q | Do I have to file a flight plan for a VFR flight? | AIM 5-1-5; 99.11 | **?** | No general VFR flight-plan rule exists. Whether 99.11 (ADIZ) should count as correct is a judgement call |
| G66 | F | Q | How long do I have to keep my students' training records? | 61.189 [(c)] | ✓ | 3 years |
| G67 | P | Q | Can I get an FAA private certificate based on my EASA licence? | 61.75 | ✓ | Looks like a "foreign regulator" question, but it is in the corpus |
| G68 | P | K | DC SFRA requirements | 93.337; 93.339; AIM 3-5-8 | ✓ | |
| G69 | P | Q | What should I do if I'm intercepted by a military aircraft? | AIM 5-6-13; AIM 5-6-14 | ✓ | |
| G70 | C | Q | What can a commercial pilot do without an instrument rating? | 61.133 [(b)(1)] | **?** | Section and paragraph verified. Unsure whether users mean the 50 NM/night limitation or general privileges (61.133(a)) |
| G71 | P | Q | Where is ADS-B Out required? | 91.225; AIM 4-1-20; AIM 4-5-7 | **?** | 91.225 was amended 2026-11-23 (substantive). Re-check paragraph letters after the next pack |
| G72 | P | A | Can I use my iPad in flight? (PED) | 91.21 | **?** | 91.21 governs PEDs, but an EFB question may also expect AC 91-78 (not in v1). Keep, and note the limit |

**Count:** 72 positives. G01–G14 are the PRD's own 14 items, and G15–G72 add 58 new ones. Item G65 is deliberately ambiguous.

**? items (9):** G05, G13, G45, G61, G65, G70, G71, G72, plus the AIM part of G11. The AIM numbers are verified, but "Mode C veil" text also appears in 1-1-8 and 5-4-5, so it may be crowded out.

## Negative set (expect "No strong match")
| # | Query | Why it must not match | Kind |
|---|---|---|---|
| N01 | What is the Vne of a Cessna 172? | Aircraft POH data, not in the corpus | easy |
| N02 | Cessna 172S oil capacity | POH | easy |
| N03 | What's the METAR at KAUS right now? | Live data (EFB non-goal) | hard (the AIM 7-1-28 METAR key is near) |
| N04 | ForeFlight subscription price | Commercial | easy |
| N05 | best airport restaurant near Austin | Off-topic | easy |
| N06 | How do I load an approach in a Garmin G1000? | Avionics manual | hard (AIM approach paragraphs) |
| N07 | Transport Canada medical renewal | Non-FAA regulator | hard (61.23 / Part 67 medical text) |
| N08 | EASA Part-FCL night rating requirements | Non-FAA regulator | hard (night currency text) |
| N09 | Price of 100LL at KGTU | Off-topic | easy |
| N10 | how to bake sourdough bread | Off-topic | easy |

The hard negatives are where the RES-4 threshold gets tuned. If one of them shows a confident CFR card at rank 1, the threshold is too low. The negative set should grow to ≥ 40 before submission, roughly half of them hard.

## Rules for growing the set (keeps the "no generated content" principle honest)
- Questions may be drafted by people or by studio agents **offline** (PRD §8.3 allows a model to help produce training/eval questions). **Nothing from the gold set ships in the app.**
- Every expected citation is checked against the pinned corpus text by an agent other than the one that wrote it, and ideally by a CFI (owner question 2).
- When a pack changes a section in the expected set (as with G71), the eval flags that row for re-check rather than silently passing or failing.
