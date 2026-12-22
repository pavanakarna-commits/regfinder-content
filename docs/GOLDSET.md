# Retrieval gold set v2: 286 positive + 72 negative questions
Owner PRD §13 expanded. v0 (G01-G72, N01-N10) written 2026-12-08; v1 (G73-G251, N11-N60) added 2026-12-09 for BUG-18; v2 (G252-G286, N61-N73) added 2026-12-10 after the QA re-check gold-set review (QA-1.0.0-m1 R9). All by the product-manager agent. v2 also corrected G04, G85, G166, G167, G180, G196 and G240, moved G93, G105, G153 and G189 from held-out to dev, relabelled N51 as hard, and turned N37 into dev positive G286.
- **Corpus edition pinned:** eCFR Title 14/49 "up to date as of 2026-12-04"; AIM Basic + Changes 1–3 effective 7/9/2026; P/CG same.
- AIM numbering changes between editions (in this edition, wake turbulence is 7-4 and flight hazards are 7-6). **Every AIM expected citation must be re-validated when the 12/24/2026 Basic lands.**

## How it is scored
- **Hit = any listed expected citation appears in the top 5 results**, compared at section level for the CFR (a §61.113(c) expectation is met by any §61.113 chunk), paragraph level for the AIM (`3-1-4`), and term level for the P/CG. The paragraph in brackets is what the result highlight should land on. That is checked separately and is not part of recall.
- **Target (SPEC NFR-5):** recall@5 ≥ 90% overall and ≥ 85% per persona slice, on ≥ 200 questions before App Store submission. v1 has 251. Keep growing it with beta "Report search" emails.
- **Negatives:** the app must show "No strong match in your selected documents" (RES-4) on ≥ 95% of them. v2 has 72 (42 hard): dev 46 (26 hard), where one unflagged negative costs 2.2 points and the gate allows at most 2 misses; held-out 26 (16 hard), where it allows at most 1.
- **Personas:** S = student/private applicant, I = instrument, C = commercial, F = CFI, P = certificated pilot, R = remote pilot (Part 107). v2 counts (all 286): S 50, P 77, I 64, C 45, F 16, R 34. Dev 198: S 41, P 62, I 40, C 19, F 12, R 24. Held-out 88: S 9, P 15, I 24, C 26, F 4, R 10.
- **Style:** Q = natural question, K = keyword, A = abbreviation/slang (exercises the KW-4 synonyms).
- **Confidence:**
  - ✓ = the section heading, and where given the paragraph, was checked against the eCFR text (versioner API, 2026-12-04) or the AIM/P-CG HTML headings (7/9/2026) on 2026-12-08. For v1 rows, every expected key was checked to exist in the built pack (`build/pack/corpus.sqlite`, 2026-12-08), and the quoted phrase in Notes was found in that section's text (in the bracketed paragraph where one is given).
  - **?** = unsure; the reason is given in the notes. 9 v0 items, 5 v1 items and 1 v2 item (G286) are marked ?.
- Citations are 14 CFR unless prefixed `49 CFR`, `AIM` or `P/CG`.

## Splits
- **Dev** = every row in "Positive set" and "Negative set". Tune synonyms, ranking weights and the RES-4 threshold on these only.
- **Held-out** = every row under a "Held-out" heading: 88 positives (31% of positives; S 9, P 15, I 24, C 26, F 4, R 10) and 26 negatives (36%). The v1 held-out rows were picked mechanically from the v1 rows only (every third new positive, every fourth new negative plus N60), because G01-G72 and N01-N10 had already been seen during tuning. The v2 rows (G252-G285 except G255, N61-N73) were written fresh on 2026-12-10 without looking at retrieval results or the synonyms file, weighted to Commercial (Part 135/121/117, R-ATP, ATP CTP, commercial maneuvers) and Instrument, and every expected key and quoted phrase was checked against pack 3 text. Four v1 held-out rows were moved to dev on 2026-12-10 because they leaked (three paraphrase dev rows, one got a targeted synonym); v2 row G255 followed after QA re-check 2 (it repeats a tuned QA probe word for word). Report held-out recall and flag rate separately, and don't change synonyms or weights to fix a held-out miss. Promote a held-out row to dev once it has been looked at, and replace it with a fresh one.
- The row format is the same in both splits. `pipeline/goldset.py` decides the split from the heading the row sits under.

## Positive set
| # | P | S | Query (as a pilot would type it) | Expected (any of) | Conf. | Notes |
|---|---|---|---|---|---|---|
| G01 | S | Q | VFR cloud clearance class E below 10,000 | 91.155 [(a) table]; AIM 3-1-4 | ✓ | PRD §13. AIM TBL 3-1-4 header row is empty in the FAA HTML (fidelity risk) |
| G02 | P | Q | Can I carry passengers at night if I landed 3 times last month at dusk? | 61.57 [(b)]; 1.1 "Night" | ✓ | PRD §13. Dusk ≠ the 61.57(b) night window; both should surface |
| G03 | S | K | Required equipment day VFR | 91.205 [(b)] | ✓ | PRD §13 |
| G04 | P | Q | What do I need to do after an accident? | 49 CFR 830.5; 830.10; 830.15; 830.2; AIM 7-7-2 | ✓ | PRD §13; AIM 7-7-2 added 2026-12-10 (QA re-check): a.1 lists the 830.5(a)(1), (2), (4)-(7) and (b) items and d.1 gives the 10-day report. Its a.1(c) is the older "structural components of a turbine engine" wording, not the current 830.5(a)(3) text, and it omits 830.5(a)(8)-(12) (note wording corrected in QA re-check 2 S7) |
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
| G62 | P | Q | Is a prop strike an accident I have to report? | 49 CFR 830.2; 49 CFR 830.5 [(a)(8)] | ✓ | "ground damage to rotor or propeller blades" is not substantial damage; AIM 7-7-2 checked 2026-12-10 and not added: it never defines "accident" or "substantial damage" and has no propeller text, so it can't answer the prop-strike question. Corrected 2026-12-10 (QA re-check 2 S7): 830.5 [(a)(8)] added (QA ruling): its only propeller item, "excluding release caused solely by ground contact", speaks directly to a prop strike; 830.2 stays primary |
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
| G73 | S | Q | How old do I have to be to solo? | 61.83 [(a)] | ✓ | text has "16 years of age" |
| G74 | S | Q | What does my instructor have to sign off before my first solo? | 61.87 [(n)] | ✓ | text has "endorse" |
| G76 | S | Q | How long does the solo cross-country for the private pilot have to be? | 61.109 [(a)(5)] | ✓ | text has "150 nautical miles" |
| G77 | S | Q | What is the minimum age to get a private pilot certificate? | 61.103 [(a)] | ✓ | text has "17 years of age" |
| G79 | S | Q | How much night training do I need for my private? | 61.109 [(a)(2)] | ✓ | text has "3 hours of night flight training" |
| G80 | S | Q | What score do I need to pass the written test? | 61.35 | ✓ | text has "passing grade" |
| G82 | S | Q | What counts as cross-country time for my private pilot hours? | 61.1 [(b)] | ✓ | text has "Cross-country time means" |
| G83 | S | Q | How far do I have to stay from clouds in Class G during the day? | 91.155 [(a) table]; AIM 3-1-4 | ✓ | Day Class G minimums are in the (a) table, not (b); text has "Class G" |
| G85 | S | Q | What is a MOA and can I fly through one VFR? | AIM 3-4-5; P/CG "MILITARY OPERATIONS AREA"; P/CG "MOA"; P/CG "SPECIAL USE AIRSPACE" | ✓ | text has "Military Operations Area"; Corrected 2026-12-10 (QA re-check R9): P/CG terms added. MILITARY OPERATIONS AREA and MOA are "See …" stubs (same convention as G190 MOCA); SPECIAL USE AIRSPACE item 3 defines a MOA |
| G86 | S | K | TFR rules | 91.137; AIM 3-5-3 | ✓ | text has "temporary flight restriction" |
| G88 | S | Q | What color are taxiway edge lights? | AIM 2-1-10 | ✓ | text has "blue" |
| G89 | S | Q | What does red over white mean on a VASI? | AIM 2-1-2 | ✓ | text has "glide path" |
| G91 | S | Q | What do I set my altimeter to before takeoff? | 91.121 [(a)] | ✓ | text has "altimeter setting" |
| G92 | S | Q | What preflight action is required before every flight? | 91.103 | ✓ | text has "become familiar with all available information" |
| G93 | S | Q | Do my passengers have to wear seat belts during takeoff and landing? | 91.107 [(a)(3)] | ✓ | text has "safety belt"; Moved to dev 2026-12-10 (QA R9): a targeted synonym was added for it during retrieval round 1 |
| G94 | S | Q | How do I make radio calls at an airport without a tower? | AIM 4-1-9 | ✓ | text has "self-announce" |
| G95 | S | Q | What frequency do I use at an airport with no tower and no UNICOM? | AIM 4-1-9; AIM 4-1-11 | ✓ | text has "MULTICOM" |
| G97 | S | Q | Which way do I turn in the pattern at an uncontrolled airport? | 91.126 [(b)(1)]; AIM 4-3-3 | ✓ | Text says "turns to the left"; no exact overlap with "which way do I turn"; text has "turns to the left" |
| G98 | S | A | SVFR wx mins | 91.157; AIM 4-4-6 | ✓ | text has "1 statute mile" |
| G100 | S | Q | Do I have to read back a hold short instruction? | AIM 4-3-18 | ✓ | text has "read back" |
| G101 | S | Q | How much instrument training does the private pilot certificate require? | 61.109 [(a)(3)] | ✓ | text has "reference to instruments" |
| G103 | S | Q | Who has the right of way, a glider or an airplane? | 91.113 [(d)] | ✓ | text has "glider has the right-of-way" |
| G104 | S | Q | How close can I fly to another airplane? | 91.111 [(a)] | ✓ | text has "collision hazard" |
| G105 | P | Q | Can my friends chip in for gas when I take them flying? | 61.113 [(c)] | ✓ | Paraphrase of G07: "chip in for gas" vs "pro rata share"; text has "pro rata share"; Moved to dev 2026-12-10 (QA R9): paraphrase of dev row G07 |
| G106 | P | Q | Can I fly for a charity fundraiser as a private pilot? | 61.113 [(d)]; 91.146 | ✓ | text has "charitable" |
| G107 | P | Q | What do I need to tow a glider? | 61.69 | ✓ | text has "tow" |
| G109 | P | Q | Does my pilot certificate expire? | 61.19 | ✓ | text has "expiration date" |
| G110 | P | Q | I lost my pilot certificate, how do I get a replacement? | 61.29 | ✓ | text has "lost or destroyed" |
| G112 | P | Q | Can I fly while taking cold medicine? | 91.17 [(a)(3)]; 61.53; AIM 8-1-1 | ✓ | text has "drug" |
| G113 | P | K | blood alcohol limit for pilots | 91.17 [(a)(4)] | ✓ | text has "0.04" |
| G115 | P | Q | Can I fly if I know I have a medical problem but my medical hasn't expired? | 61.53 | ✓ | text has "medical deficiency" |
| G116 | P | Q | When does my second class medical turn into third class privileges? | 61.23 [(d)] | ✓ | text has "second-class medical certificate" |
| G118 | P | Q | What lights do I need on at night? | 91.209 [(a)] | ✓ | text has "position lights" |
| G119 | P | Q | How much fuel reserve is required for a day VFR flight? | 91.151 [(a)(1)] | ✓ | text has "30 minutes" |
| G121 | P | Q | Do my passengers need oxygen above 15,000 feet? | 91.211 [(a)(3)] | ✓ | text has "15,000 feet" |
| G122 | P | Q | Is it legal to do aerobatics over a city? | 91.303 | ✓ | text has "congested area" |
| G124 | P | Q | Can I take off with frost on the wings? | 91.527; AIM 7-6-15 | **?** | 91.527 applies only to Part 91 subpart F airplanes (large, turbine multiengine). AIM 7-6-15 is the closest text for small GA; text has "frost" |
| G125 | P | Q | How do I recognize carbon monoxide poisoning? | AIM 8-1-4 | ✓ | text has "carbon monoxide" |
| G127 | P | Q | How long should I wait to fly after scuba diving? | AIM 8-1-2 | ✓ | text has "SCUBA" |
| G128 | P | A | IMSAFE checklist | AIM 8-1-1 | ✓ | AIM says "PERSONAL CHECKLIST. I'm physically and mentally safe"; the word IMSAFE never appears (synonym needed); text has "PERSONAL CHECKLIST" |
| G130 | P | Q | How do I report a near midair collision? | AIM 7-7-3 | ✓ | text has "near midair collision" |
| G131 | P | A | Should I file a NASA report after an airspace bust? | AIM 7-7-1; 91.25 | ✓ | "NASA report" is slang for an ASRS report; text has "Aviation Safety Reporting" |
| G133 | P | Q | When is my annual inspection due? | 91.409 [(a)] | ✓ | text has "12 calendar months" |
| G134 | I | Q | How often does the pitot-static system need to be checked for IFR? | 91.411 [(a)] | ✓ | text has "24 calendar months" |
| G136 | P | Q | Do I need to record AD compliance in the aircraft logbooks? | 91.417 [(a)(2)] | ✓ | text has "airworthiness directive" |
| G137 | P | Q | How do I register my airplane with the FAA? | 47.31; 47.3 | ✓ | text has "Registration" |
| G139 | P | Q | How tall do the N-numbers on my plane have to be? | 45.29 | ✓ | text has "12 inches" |
| G140 | P | Q | What counts as a serious injury for NTSB reporting? | 49 CFR 830.2 | ✓ | text has "Serious injury" |
| G142 | P | Q | How long after an accident do I have to file the NTSB report? | 49 CFR 830.15 [(a)]; AIM 7-7-2 | ✓ | AIM 7-7-2 d.1.a "Within 10 days after an accident"; text has "10 days" |
| G143 | P | Q | What are the operating limits for an experimental amateur-built airplane? | 91.319 | ✓ | text has "experimental certificate" |
| G145 | P | Q | What does a sport pilot need to fly into Class B airspace? | 61.325; 91.131 [(b)(1)] | ✓ | text has "Class B" |
| G146 | P | K | ultralight rules | Part 103 (103.1) | ✓ | text has "ultralight vehicle" |
| G148 | P | Q | Tips for flying in the mountains | AIM 7-6-7 | ✓ | text has "mountain" |
| G149 | P | Q | When should I use 121.5? | AIM 6-3-1; AIM 6-3-2 | ✓ | text has "121.5" |
| G151 | I | K | squawk 7600 lost radio | AIM 6-4-2; AIM 6-4-1; 91.185 | ✓ | text has "7600" |
| G152 | P | Q | How do I ditch in the water? | AIM 6-3-3 | ✓ | text has "ditching" |
| G153 | I | Q | What do I need to log every six months to stay IFR current? | 61.57 [(c)] | ✓ | Paraphrase of G08; text has "six instrument approaches"; Moved to dev 2026-12-10 (QA R9): paraphrase of dev row G08 |
| G154 | I | A | IPC requirements | 61.57 [(d)] | ✓ | text has "instrument proficiency check" |
| G155 | I | Q | How much cross-country PIC time do I need for the instrument rating? | 61.65 [(d)(1)] | ✓ | text has "50 hours of cross-country time as pilot in command" |
| G157 | I | Q | How often do I need a VOR check for IFR? | 91.171 [(a)] | ✓ | text has "30 days" |
| G158 | I | Q | What is the allowed error for a VOT check? | 91.171 [(b)]; AIM 1-1-4 | ✓ | text has "4 degrees" |
| G160 | I | Q | What altitudes do I fly IFR going east? | 91.179 | ✓ | text has "odd thousand" |
| G161 | I | Q | What do I have to report to ATC without being asked on an IFR flight? | 91.183; 91.187; AIM 5-3-3 | ✓ | text has "vacating" |
| G163 | I | Q | What do I need to see to continue below DA? | 91.175 [(c)] | ✓ | Paraphrase of G47; text has "approach light system" |
| G164 | I | Q | When must I go missed? | 91.175 [(e)]; AIM 5-4-21 | ✓ | text has "missed approach" |
| G166 | I | Q | What's the difference between a contact approach and a visual approach? | AIM 5-4-25; AIM 5-4-23; P/CG "CONTACT APPROACH"; P/CG "VISUAL APPROACH" | ✓ | text has "contact approach"; Corrected 2026-12-10 (QA re-check R9): both P/CG definitions added |
| G167 | S | Q | What does "cleared for the option" mean? | AIM 4-3-23; P/CG "CLEARED FOR THE OPTION"; P/CG "OPTION APPROACH" | ✓ | text has "option"; Corrected 2026-12-10 (QA re-check R9): P/CG terms added; text has "touch‐and‐go" |
| G169 | I | Q | What is a clearance void time? | AIM 5-2-7; P/CG "CLEARANCE VOID IF NOT OFF BY (TIME)" | ✓ | text has "void time" |
| G170 | I | Q | Can I fly an RNAV GPS approach without WAAS? | AIM 1-1-17; AIM 1-1-18 | **?** | The answer (LNAV minima without WAAS) is spread over 1-1-17 and 1-1-18; chart notes in 5-4-5 may also be expected; text has "LNAV" |
| G172 | I | Q | What is VFR on top? | AIM 4-4-8 | ✓ | text has "VFR-on-top" |
| G173 | I | Q | When is a procedure turn not required? | AIM 5-4-9; 91.175 [(j)] | ✓ | text has "procedure turn" |
| G175 | I | K | cold temperature airport altitude correction | AIM 7-3-4; AIM 7-3-5 | ✓ | text has "Cold Temperature" |
| G176 | I | Q | How much fuel do I need for an IFR flight with an alternate? | 91.167 [(a)] | ✓ | text has "45 minutes" |
| G178 | I | Q | Do I need DME above FL240? | 91.205 [(e)] | ✓ | text has "24,000 feet" |
| G179 | I | Q | What instruments are required for IFR flight? | 91.205 [(d)] | ✓ | text has "instrument flight rules" |
| G181 | I | Q | What should I do if I suspect GPS jamming? | AIM 1-2-4 | ✓ | text has "jamming" |
| G182 | I | Q | What is a safety alert from ATC? | AIM 4-1-16; AIM 5-5-7; P/CG "SAFETY ALERT" | ✓ | text has "safety alert" |
| G184 | I | Q | Do I have to fly the obstacle departure procedure? | AIM 5-2-9 | ✓ | text has "obstacle departure" |
| G185 | I | Q | Can I use a simulator for my instrument currency? | 61.57 [(c)] | ✓ | text has "aviation training device" |
| G187 | I | K | side-step maneuver | AIM 5-4-19 | ✓ | text has "side-step" |
| G188 | I | Q | How long are the holding legs above 14,000 feet? | AIM 5-3-8 | ✓ | text has "14,000" |
| G189 | I | Q | Lost comms in IMC, what altitude do I fly? | 91.185 [(c)]; AIM 6-4-1 | ✓ | Paraphrase of G12; text has "highest"; Moved to dev 2026-12-10 (QA R9): paraphrase of dev row G12 |
| G190 | I | A | MEA vs MOCA | 91.177 [(a)(1)]; P/CG "MINIMUM OBSTRUCTION CLEARANCE ALTITUDE (MOCA)"; P/CG "MOCA"; P/CG "MINIMUM EN ROUTE IFR ALTITUDE (MEA)" | ✓ | text has "MOCA" |
| G191 | C | Q | How many hours do I need for a commercial pilot certificate? | 61.129 [(a)] | ✓ | text has "250 hours" |
| G193 | C | Q | Can I fly banner towing with just a commercial certificate? | 119.1 [(e)]; 91.311 | **?** | 119.1(e)(4)(ii) excludes banner towing from Part 119; 91.311 needs a certificate of waiver. Whether 61.133 should also count is open; text has "banner towing" |
| G194 | C | Q | Can I fly sightseeing rides for hire without a Part 135 certificate? | 91.147; 119.1 [(e)(2)] | ✓ | text has "25-statute mile radius" |
| G196 | C | Q | What are the duty and rest limits for Part 135 pilots? | 135.267; 135.265; 135.263; 135.261 | ✓ | text has "rest"; Corrected 2026-12-10 (QA re-check R9): the rest of Subpart F added (135.261 says which section applies, 135.263 all operators, 135.265 scheduled ops) |
| G197 | C | Q | How many hours does a Part 135 VFR PIC need? | 135.243 [(b)] | ✓ | text has "500 hours" |
| G199 | C | Q | How often does a Part 135 pilot need a competency check? | 135.293 | ✓ | text has "competency check" |
| G200 | C | Q | Can a commercial pilot get paid to fly someone else's plane? | 61.133 [(a)] | ✓ | text has "compensation or hire" |
| G202 | C | Q | What is the age limit for airline pilots? | 121.383 [(d)] | ✓ | text has "65th birthday" |
| G203 | C | Q | How much rest does an airline pilot need before a flight duty period? | 117.25 | ✓ | text has "10 consecutive hours" |
| G205 | C | Q | How many hours do I need for an ATP? | 61.159 [(a)] | ✓ | text has "1,500 hours" |
| G206 | C | A | What is an R-ATP? | 61.160 | ✓ | "R-ATP" never appears in the text (synonym needed); 61.160 heading says "restricted privileges"; text has "restricted privileges" |
| G208 | C | Q | How do I add a multiengine rating to my commercial? | 61.63 [(c)] | ✓ | text has "class rating" |
| G209 | C | Q | Can I count SIC time toward the ATP? | 61.159 | ✓ | 61.159(a)(5) credits SIC time performing PIC duties; text has "second in command" |
| G211 | C | Q | Can I log PIC as sole manipulator in an airplane I'm rated for even if I'm not the PIC? | 61.51 [(e)] | ✓ | text has "sole manipulator" |
| G212 | C | Q | What maneuvers are on the commercial pilot practical test? | 61.127 [(b)] | ✓ | "maneuvers" vs "areas of operation"; text has "areas of operation" |
| G214 | F | Q | What endorsement does my student need before the private checkride? | 61.39 [(a)]; 61.103 [(f)] | ✓ | text has "endorsement" |
| G215 | F | Q | Who can endorse a student for the knowledge test? | 61.35 [(a)] | ✓ | text has "endorsement" |
| G217 | F | Q | What does a CFI need to give instrument training? | 61.195 [(c)] | ✓ | text has "instrument rating" |
| G218 | F | Q | How do I keep my flight instructor certificate current? | 61.197 [(a)] | ✓ | Paraphrase of G45; text has "flight instructor" |
| G220 | F | Q | What does a CFI need to teach in a twin? | 61.195 [(f)] | ✓ | text has "multiengine" |
| G221 | F | Q | Can a CFI give an endorsement to fly a high performance airplane? | 61.31 [(f)]; 61.195 | ✓ | text has "high-performance" |
| G223 | R | Q | Do I have to register my drone? | 107.13; Part 48 | ✓ | Any Part 48 section or 107.13 counts; text has "regist" |
| G224 | R | Q | Can I fly my drone over people? | 107.39 | ✓ | text has "human being" |
| G226 | R | Q | Can I fly my drone in Class C airspace? | 107.41 | ✓ | text has "Class C" |
| G227 | R | Q | Can I fly my drone from a moving car? | 107.25 | ✓ | text has "moving vehicle" |
| G229 | R | Q | What's the minimum visibility to fly a drone? | 107.51 [(c)] | ✓ | text has "3 statute miles" |
| G230 | R | Q | How far from clouds does my drone need to stay? | 107.51 [(d)] | ✓ | text has "500 feet below the cloud" |
| G232 | R | Q | Do I need a spotter if I'm flying with FPV goggles? | 107.31; 107.33 | ✓ | "FPV goggles" vs "visual line of sight"; text has "visual line of sight" |
| G233 | R | Q | Do I have to report a drone crash to the FAA? | 107.9 | ✓ | text has "report" |
| G235 | R | Q | Do I need anti-collision lights for night drone flights? | 107.29 [(b)] | ✓ | text has "anti-collision" |
| G236 | R | Q | How old do I have to be to get a remote pilot certificate? | 107.61 [(a)]; AIM 11-5-1 | ✓ | text has "16 years" |
| G238 | R | Q | Can I drop a package from my drone? | 107.23 [(b)] | ✓ | text has "drop" |
| G239 | R | Q | Can I fly my drone after a couple of beers? | 107.27; 91.17 | ✓ | 107.27 incorporates 91.17; text has "alcohol" |
| G241 | R | Q | How do I get a waiver to fly my drone beyond visual line of sight? | 107.200; 107.205 | ✓ | text has "waiver" |
| G242 | R | Q | I only fly my drone for fun, do I need Part 107? | AIM 11-4-1; AIM 11-2-1; AIM 11-5-1 | ✓ | 14 USC 44809 is not in the corpus; the AIM paraphrases it; text has "recreational" |
| G244 | R | Q | Can my drone carry hazardous materials? | 107.36 | ✓ | text has "hazardous material" |
| G245 | R | Q | Do drones have to give way to airplanes? | 107.37 | ✓ | text has "right of way" |
| G247 | R | Q | Do I need a medical certificate to fly a drone commercially? | 107.17; 107.61 | ✓ | text has "medical condition" |
| G248 | R | Q | Can my drone have ADS-B Out? | 107.53; 89.125 | ✓ | text has "ADS-B Out" |
| G250 | R | Q | What drones qualify for Category 1 operations over people? | 107.110 | ✓ | text has "0.55 pounds" |
| G251 | R | Q | What does a visual observer have to do? | 107.33 | ✓ | text has "visual observer" |
| G255 | C | A | What is the sterile cockpit rule? | 121.542 [(a)-(c)]; 135.100 | ✓ | "sterile" never appears in either section (synonym needed); text has "critical phase of flight"; Moved to dev 2026-12-10 (QA re-check 2 S7): word for word the QA-1.0.0-m1 probe that a synonym was tuned for in retrieval round 1 |
| G286 | P | Q | What is the takeoff distance of a Cessna 172 at 5,000 feet density altitude? | AIM 7-6-7 [i.] | **?** | Was negative N37 until 2026-12-10. AIM 7-6-7 i. answers it generically ("An average small airplane … requiring 1,000 feet for takeoff at sea level … will require a takeoff run of approximately 2,000 feet at an operational altitude of 5,000 feet"), so it breaks the "no answer in the corpus" rule. The C172 figure itself is POH data. Dev, because it was looked at during tuning; text has "density altitude" |

**Count:** 198 dev positives (192 + G93, G105, G153, G189 moved from held-out + G255 moved from held-out + G286, formerly N37). G01–G14 are the PRD's own 14 items, G15–G72 were added in v0, and the v1 rows not held out follow. Item G65 is deliberately ambiguous.

**v0 ? items (9):** G05, G13, G45, G61, G65, G70, G71, G72, plus the AIM part of G11. The AIM numbers are verified, but "Mode C veil" text also appears in 1-1-8 and 5-4-5, so it may be crowded out.
**v1 ? items (5):** G102, G124, G170, G193, G195.
**v2 ? items (1):** G286 (formerly N37).

## Held-out positive set
| # | P | S | Query (as a pilot would type it) | Expected (any of) | Conf. | Notes |
|---|---|---|---|---|---|---|
| G75 | S | Q | Do I need a medical to fly solo as a student pilot? | 61.23 [(a)(3)] | ✓ | text has "student pilot" |
| G78 | S | Q | Can a student pilot fly solo at night? | 61.87 [(o)] | ✓ | text has "night" |
| G81 | S | Q | If I fail my checkride how soon can I retake it? | 61.49 | ✓ | No waiting period in the current text; 61.49 requires additional training and an endorsement; text has "retest" |
| G84 | S | Q | Am I allowed to fly through a restricted area? | 91.133 [(a)]; AIM 3-4-3 | ✓ | text has "restricted area" |
| G87 | S | Q | What do the hold short lines on the taxiway look like? | AIM 2-3-5 | ✓ | text has "holding position markings" |
| G90 | S | Q | What color is the rotating beacon at a civilian airport? | AIM 2-1-9 | ✓ | text has "green" |
| G96 | S | Q | What is the normal traffic pattern altitude? | AIM 4-3-3 | ✓ | text has "1,000 feet above ground level" |
| G99 | S | Q | What does "line up and wait" mean? | AIM 5-2-5; P/CG "LINE UP AND WAIT (LUAW)" | ✓ | text has "Line up and wait" |
| G102 | S | Q | What should I do if I get lost on a VFR cross-country? | AIM 6-2-1; AIM 6-3-2 | **?** | AIM 6-2-1 (radar help for VFR aircraft in difficulty) never says "lost"; 6-3-2 does ("if lost, last known position"); text has "lost" |
| G108 | P | Q | When do I need a type rating? | 61.31 [(a)] | ✓ | text has "type rating" |
| G111 | P | Q | Do I have to carry my pilot certificate when I fly? | 61.3 [(a)] | ✓ | text has "physical possession" |
| G114 | P | Q | Do I have to report a DUI to the FAA? | 61.15 [(e)] | ✓ | text has "motor vehicle action" |
| G117 | P | Q | Can I fly my plane to Mexico? | 91.707 | ✓ | Customs/eAPIS rules are not in the corpus; 91.707 is the flight-plan rule only; text has "Mexico" |
| G120 | P | Q | How long can I fly above 12,500 feet without oxygen? | 91.211 [(a)(1)] | ✓ | text has "30 minutes" |
| G123 | P | Q | Am I allowed to drop things out of my airplane? | 91.15 | ✓ | text has "dropped" |
| G126 | P | Q | What causes spatial disorientation? | AIM 8-1-5 | ✓ | text has "disorientation" |
| G129 | P | Q | How far should I stay away from a thunderstorm? | AIM 7-1-27 | ✓ | text has "20 miles" |
| G132 | P | Q | Who is responsible for keeping my airplane airworthy? | 91.403 [(a)]; 91.7 | ✓ | text has "primarily responsible" |
| G135 | P | Q | What maintenance records does the owner have to keep? | 91.417 [(a)] | ✓ | text has "records" |
| G138 | P | Q | How often do I have to renew my aircraft registration? | 47.40 [(a)] | ✓ | text has "seven years" |
| G141 | P | Q | Do I have to report a flight control failure if nobody got hurt? | 49 CFR 830.5 [(a)(1)]; AIM 7-7-2 | ✓ | AIM 7-7-2 a.1.a restates the 830.5 list; text has "flight control system" |
| G144 | P | Q | Can a sport pilot fly at night? | 61.329 | ✓ | text has "night" |
| G147 | P | Q | How high do I have to fly over a national park or wildlife refuge? | AIM 7-5-6 | ✓ | text has "2,000 feet" |
| G150 | P | Q | What should I squawk in an emergency? | AIM 6-2-2 | ✓ | text has "7700" |
| G156 | I | Q | How long is the long IFR cross-country for the instrument rating? | 61.65 [(d)] | ✓ | text has "250 nautical miles" |
| G159 | I | Q | What's the minimum IFR altitude over mountains if there's no published minimum? | 91.177 [(a)] | ✓ | text has "2,000 feet" |
| G162 | I | Q | Are there takeoff minimums for Part 91 IFR departures? | 91.175 [(f)] | ✓ | Trick question: 91.175(f) applies only to Parts 121, 125, 129 and 135, so Part 91 has no standard takeoff minimums; text has "takeoff minimums" |
| G165 | I | K | maximum holding airspeeds | AIM 5-3-8 | ✓ | text has "Airspeed (KIAS)" |
| G168 | I | Q | How do I cancel IFR when landing at an uncontrolled field? | AIM 5-1-15 | ✓ | text has "cancel" |
| G171 | I | Q | When can I use GPS instead of an ADF or DME? | AIM 1-2-3 | ✓ | text has "substitut" |
| G174 | I | Q | What is RVR and how is it measured? | AIM 7-1-13; P/CG "RUNWAY VISUAL RANGE (RVR)" | ✓ | text has "Runway Visual Range" |
| G177 | I | Q | What has to be in an IFR flight plan? | 91.169 [(a)] | ✓ | text has "information" |
| G180 | I | A | What is RVSM? | P/CG "REDUCED VERTICAL SEPARATION MINIMUM (RVSM) AIRSPACE"; Part 91 Appendix G; AIM 4-6-1 [b.]; 91.180 | ✓ | Corrected 2026-12-10 (QA re-check R9): the P/CG term and Appendix G Section 1 define RVSM (1,000 ft between FL 290 and FL 410); AIM 4-6-1 b. gives the FL 290-410 mandate; 91.180 is the operating rule and is kept. No bracket on Appendix G: its "Section N" headings have no paragraph path of their own (BUG-38). AIM 4-6-3/4-6-4/4-6-5/4-6-10 mention RVSM but assume the reader knows it, so they are not added; text has "Reduced Vertical Separation Minimum" |
| G183 | I | A | What is a STAR? | AIM 5-4-1; P/CG "STANDARD TERMINAL ARRIVAL (STAR)" | ✓ | text has "Standard Terminal Arrival" |
| G186 | I | A | What is a TAA on an approach chart? | AIM 5-4-5 | ✓ | text has "Terminal Arrival Area" |
| G192 | C | Q | How old must I be to get a commercial certificate? | 61.123 [(a)] | ✓ | text has "18 years" |
| G195 | C | Q | Do I need a Part 135 certificate to fly charters? | 119.5 | **?** | 119.5 is the certificate rule. A commercial pilot may expect 119.21/119.23 or Part 135 applicability instead; text has "air carrier certificate" |
| G198 | C | K | Part 135 IFR PIC 1200 hours | 135.243 [(c)] | ✓ | text has "1,200 hours" |
| G201 | C | Q | How much night flying do I need for the commercial? | 61.129 [(a)] | ✓ | text has "night" |
| G204 | C | K | flight duty period limits airline pilots | 117.13; 117.17 | ✓ | text has "flight duty period" |
| G207 | C | Q | What certificate do I need to do crop dusting? | 137.11 | ✓ | text has "agricultural aircraft operator certificate" |
| G210 | C | Q | What do I need to act as second in command of a jet? | 61.55 | ✓ | text has "second-in-command" |
| G213 | C | Q | Do I need a second class medical to fly for hire? | 61.23 [(a)(2)] | ✓ | text has "second class medical certificate" |
| G216 | F | Q | What spin training does a CFI applicant need? | 61.183 [(i)] | ✓ | text has "spin" |
| G219 | F | Q | What are the requirements to become a ground instructor? | 61.213 | ✓ | text has "ground instructor" |
| G222 | R | Q | Do I need a license to fly my drone for my real estate business? | 107.12 | ✓ | text has "remote pilot certificate" |
| G225 | R | Q | Can I fly my drone near an airport? | 107.41; 107.43 | ✓ | text has "airport" |
| G228 | R | Q | How fast can my drone go under Part 107? | 107.51 [(a)] | ✓ | text has "87 knots" |
| G231 | R | Q | Can one pilot fly more than one drone at a time? | 107.35 | ✓ | text has "more than one" |
| G234 | R | Q | What's the max weight for a drone under Part 107? | 107.3; 107.1 | ✓ | text has "55 pounds" |
| G237 | R | Q | Can I fly my drone above 400 feet next to a cell tower? | 107.51 [(b)] | ✓ | text has "400-foot radius" |
| G240 | R | Q | What do I have to check before every drone flight? | 107.49; 107.15 [(a)] | ✓ | 107.49 heading has "Preflight"; Corrected 2026-12-10 (QA re-check R9): 107.15(a) added, "Prior to each flight, the remote pilot in command must check the small unmanned aircraft system" |
| G243 | R | A | What is a FRIA? | 89.205; 89.210; AIM 11-4-4 | ✓ | text has "FAA-recognized identification area" |
| G246 | R | Q | Can I fly my drone in a TFR? | 107.47; 107.45 | ✓ | 107.47 points to 91.137-91.145 and 99.7; text has "91.137" |
| G249 | R | Q | Can I fly my drone over moving cars? | 107.145 | ✓ | text has "moving vehicles" |
| G252 | C | Q | Do I need to do clearing turns before practicing chandelles and lazy eights? | AIM 4-4-15 [f.4] | ✓ | Commercial maneuvers; text has "chandelles, lazy eights" |
| G253 | C | Q | Can I use a technically advanced airplane instead of a complex for my commercial training? | 61.129 [(a)(3)(ii)] | ✓ | text has "technically advanced airplane" |
| G254 | C | Q | What ground knowledge areas do I need to study for the commercial pilot written? | 61.125 [(b)] | ✓ | text has "aeronautical knowledge areas" |
| G256 | C | Q | How many flight attendants does an airliner with 150 seats need? | 121.391 [(a)(4)] | ✓ | Numeric reasoning (150 seats = 2 + 1); text has "additional flight attendant" |
| G257 | C | Q | What happens if I tell my airline I'm too fatigued to fly? | 117.5 [(b), (c)] | ✓ | text has "too fatigued" |
| G258 | C | Q | What are the yearly flight time limits for airline pilots? | 117.23 [(b)]; 121.503 [(e)]; 121.515 | ✓ | Corrected 2026-12-10 (QA re-check 2 S7): 121.503(e) and 121.515 added, the Part 121 limits that still apply outside Part 117 (e.g. all-cargo); text has "1,000 hours" |
| G259 | C | Q | Can the captain extend a flight duty period after a delay before takeoff? | 117.19 [(a)] | ✓ | text has "extend the maximum flight duty period" |
| G260 | C | Q | How many hours do I need for a restricted ATP with an aviation degree? | 61.160 [(b)] | ✓ | R-ATP; text has "Bachelor's degree" |
| G261 | C | A | What does the ATP CTP course include? | 61.156 | ✓ | "CTP" never appears in the text (synonym needed); text has "30 hours of classroom instruction" |
| G262 | C | Q | How often does a Part 135 PIC need an instrument proficiency check? | 135.297 [(a)] | ✓ | text has "6th calendar month" |
| G263 | C | K | Part 135 line check | 135.299 [(a)] | ✓ | text has "12th calendar month" |
| G264 | C | Q | How many takeoffs and landings does a Part 135 captain need to carry passengers? | 135.247 [(a)] | ✓ | 61.57 states the same 90-day rule for all PICs but is not the Part 135 rule, so it is not listed; text has "three takeoffs and three landings" |
| G265 | C | Q | How much fuel reserve does a Part 135 VFR flight need at night? | 135.209 [(a)(2)] | ✓ | text has "45 minutes" |
| G266 | C | Q | Can I fly Part 135 passengers IFR single-pilot without a copilot? | 135.101; 135.105 | ✓ | "copilot" vs "second in command"; text has "autopilot" |
| G267 | C | Q | Can a Part 135 flight take off IFR if the destination is forecast below minimums? | 135.219 | ✓ | text has "landing minimums" |
| G268 | C | Q | When does a Part 91 jet need a second in command? | 91.531 [(a)] | ✓ | "jet" vs "type certificated for more than one required pilot"; text has "second in command" |
| G269 | C | Q | How low can a Part 135 airplane fly VFR at night? | 135.203 [(a)(2)] | ✓ | text has "1,000 feet above the highest obstacle" |
| G270 | C | Q | When do Part 135 pilots have to use oxygen in an unpressurized airplane? | 135.89 [(a)] | ✓ | text has "10,000 feet through 12,000 feet" |
| G271 | I | Q | What does a cruise clearance let me do? | P/CG "CRUISE"; AIM 4-4-3 | ✓ | text has "intermediate altitude" |
| G272 | I | Q | What does "descend at pilot's discretion" mean? | P/CG "PILOT'S DISCRETION"; AIM 4-4-10 [c.] | ✓ | text has "vacated an altitude" |
| G273 | I | A | What is the MSA on an approach plate? | P/CG "MINIMUM SAFE ALTITUDE (MSA)"; P/CG "MSA"; AIM 5-4-5 [c.] | ✓ | P/CG "MSA" is a "See …" stub; text has "1,000 feet" |
| G274 | I | Q | What does ATC mean by "resume own navigation"? | P/CG "RESUME OWN NAVIGATION" | ✓ | text has "navigational responsibility" |
| G275 | I | Q | What do I have to comply with on a "climb via SID" clearance? | P/CG "CLIMB VIA"; AIM 5-2-9; AIM 4-4-12; AIM 5-5-9 [b.5.b] | ✓ | Corrected 2026-12-10 (QA re-check 2 S7): AIM 5-5-9 b.5.b added (same "Climb via SID" note as 4-4-12); text has "altitude restrictions" |
| G276 | I | A | What is a VDP on a nonprecision approach? | AIM 5-4-5 [h.]; P/CG "VISUAL DESCENT POINT"; P/CG "VDP" | ✓ | P/CG "VDP" is a "See …" stub; text has "MDA" |
| G277 | I | A | What is an EFC time in a hold? | P/CG "EXPECT FURTHER CLEARANCE (TIME)"; P/CG "EFC"; AIM 5-3-8 [a.] | ✓ | P/CG "EFC" is a "See …" stub; text has "clearance limit" |
| G278 | I | Q | How many satellites does a GPS need for RAIM? | AIM 1-1-17 | ✓ | text has "minimum of 5 satellites" |
| G279 | I | Q | Do I have to be IFR above 18,000 feet? | 91.135; AIM 3-2-2 [a., b.] | ✓ | 91.135 says IFR but not 18,000 (Class A is defined in 71.33 and AIM 3-2-2 a.); text has "IFR" |
| G280 | I | Q | Can I refuse an ATC clearance I think is unsafe? | AIM 4-4-1 [b.]; 91.123 [(a)]; 91.3 | ✓ | "refuse" never appears; AIM 4-4-1 b. says to request an amended clearance; text has "amended clearance" |
| G281 | I | Q | What's the maximum speed in a procedure turn? | AIM 5-4-9 | ✓ | text has "200 knots" |
| G282 | I | Q | Can ATC vector me below the published MEA? | P/CG "MINIMUM VECTORING ALTITUDE (MVA)" | ✓ | text has "lower than the published MEA" |
| G283 | I | Q | How far from the runway am I protected when circling to land? | AIM 5-4-20 | ✓ | text has "Circling approach protected areas" |
| G284 | F | Q | How long must I have been a CFI before I can train new CFI applicants? | 61.195 [(h)] | ✓ | text has "24 calendar months" |
| G285 | F | Q | Do CFI applicants have to study the fundamentals of instructing? | 61.185 [(a)(1)] | ✓ | text has "fundamentals of instructing" |

**Count:** 88 held-out positives (55 from v1 + 33 new v2 rows, G252-G285 without G255).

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
| N11 | How do I change a flat tire on my car? | Off-topic | easy |
| N12 | best noise cancelling headset for student pilots | Product shopping | easy |
| N13 | How much does it cost to get a private pilot license? | Cost; not regulatory | easy |
| N15 | What will the weather be like in Denver tomorrow afternoon? | Live forecast data (EFB non-goal) | hard (AIM 7-1 weather products) |
| N16 | TAF for KDEN | Live data | hard (AIM 7-1-28 TAF key) |
| N17 | DJI Mini 4 Pro battery life | Drone product spec | hard (Part 107 / AIM 11 drone text) |
| N19 | What is the stall speed of a Piper Cherokee? | POH data | hard (stall wording in 61.x training items) |
| N20 | At what altitude should I pull the CAPS parachute in a Cirrus SR22? | POH / manufacturer | hard (91.307 parachutes) |
| N21 | How much does an annual inspection usually cost? | Price; not regulatory | hard (91.409 annual) |
| N23 | How do I sync my ForeFlight logbook with Garmin Pilot? | App how-to | hard (61.51 logbook text) |
| N24 | UK CAA PPL medical requirements | Non-FAA regulator | hard (61.23 / Part 67) |
| N25 | Transport Canada rules for flying a drone in basic operations | Non-FAA regulator | hard (Part 107) |
| N27 | Australia CASA night VFR rating requirements | Non-FAA regulator | hard (61.57 / 61.110 night text) |
| N28 | What is the average salary of an airline pilot? | Off-topic (jobs) | easy |
| N29 | Which airlines are hiring pilots right now? | Off-topic (jobs) | easy |
| N31 | What is the best technique for a crosswind landing? | Flying technique (Airplane Flying Handbook, not in corpus) | hard (AIM wind / landing paragraphs) |
| N32 | How do I recover from a spin in a Cessna 152? | POH / technique | hard (61.183(i), 91.307 spin text) |
| N33 | What is the best way to study for the private pilot written test? | Study advice | hard (61.35 / 61.105 knowledge test) |
| N35 | What are Vx and Vy for a Diamond DA40? | POH data | hard |
| N36 | How do I do a weight and balance for a Piper Archer? | POH / calculation | hard |
| N39 | Who won the Reno Air Races last year? | Off-topic | easy |
| N40 | Which airlines pay flight attendants the most? | Careers / pay | hard (Part 121 flight attendant rules) |
| N41 | How does the A320 hydraulic system work? | Aircraft systems manual | easy |
| N43 | How do I apply for TSA PreCheck? | Passenger security program | hard (49 CFR 1552 TSA text) |
| N44 | What is the best drone for real estate photography? | Product shopping | hard (Part 107) |
| N45 | Can I fly my drone in Japan? | Non-FAA regulator | hard (Part 107) |
| N47 | Is it safe to fly through the Bermuda Triangle? | Off-topic | easy |
| N48 | How many calories are in a banana? | Off-topic | easy |
| N49 | python list comprehension syntax | Off-topic | easy |
| N51 | When does Oshkosh AirVenture start this year? | Events | hard (AIM 4-1-21 b.1 names "EAA AirVenture Oshkosh"; relabelled from easy 2026-12-10, QA re-check R9) |
| N52 | How do I apply for an aviation scholarship? | Off-topic | easy |
| N53 | Phoenix Sky Harbor airport parking rates | Off-topic | easy |
| N55 | Who invented the airplane? | General knowledge | easy |
| N56 | How much compensation do I get under EU261 for a delayed flight? | Passenger rights, non-US | hard |
| N57 | What is the difference between common carriage and private carriage? | Defined in AC 120-12A, not in the v1 corpus. Reviewed 2026-12-10 (QA R9): 119.5(h) and 119.23 use both terms without defining them. Kept, but arguable: don't move the RES-4 threshold for this row alone | hard (Part 119 / 135 text) |
| N59 | What headset jack does a Cessna 172 use? | Aircraft equipment | easy |

The hard negatives are where the RES-4 threshold gets tuned. If one of them shows a confident CFR card at rank 1, the threshold is too low. A negative must have **no** answer in the corpus. Three v1 drafts were dropped for that reason (filing a flight plan, density altitude, becoming a flight attendant: the AIM or Part 121 partly answers them). N37 (C172 takeoff distance at 5,000 ft density altitude) failed the same test on review 2026-12-10 (AIM 7-6-7 i. gives the generic figure) and became dev positive G286; the ID N37 is retired.

## Held-out negative set (expect "No strong match")
| # | Query | Why it must not match | Kind |
|---|---|---|---|
| N14 | flight schools near me | Location search | easy |
| N18 | How do I update the firmware on my DJI drone? | Drone manufacturer manual | hard (Part 107 / Part 89 equipment text) |
| N22 | How do I load a flight plan into a Garmin GTN 650? | Avionics manual | hard (AIM 5-1 flight plans) |
| N26 | EASA open category A1 drone rules | Non-FAA regulator | hard (Part 107) |
| N30 | How can I get over my fear of flying as a passenger? | Off-topic | easy |
| N34 | What are the ACS tolerances for steep turns on the private checkride? | ACS, not in the v1 corpus | hard (61.107, Part 61 Appendix A) |
| N38 | What is the fuel burn of a Cessna 182 at 65 percent power? | POH data | hard (91.151 fuel) |
| N42 | What is MCAS on the Boeing 737 MAX? | Aircraft systems / news | hard |
| N46 | What is the pass rate for the private pilot checkride? | Statistics. Reviewed 2026-12-10 (QA R9): 141.5(d) and 61.195(h)(2)(ii) set 80% pass-rate requirements for schools and instructors, not the national statistic. Kept | hard (61.43 practical tests) |
| N50 | What's the frequency for Austin approach? | Chart / Chart Supplement data | hard (AIM approach control) |
| N54 | How does a jet engine work? | General knowledge | easy |
| N58 | How do I convert my FAA pilot certificate to an EASA licence? | Non-FAA regulator (the reverse of G67, which is in the corpus) | hard (61.75 foreign licence text) |
| N60 | How do I get a refund on my airline ticket? | Passenger issue | easy |
| N61 | How do I reset my iPhone to factory settings? | Off-topic | easy |
| N62 | What is the capital of Australia? | General knowledge | easy |
| N63 | How long should I boil an egg? | Off-topic | easy |
| N64 | How do I file my federal income taxes? | Off-topic | easy (91.501 mentions "airport taxes" only) |
| N65 | Best credit card for earning airline miles | Product shopping | easy |
| N66 | How do I reset my email password? | Off-topic | easy |
| N67 | What is the maximum demonstrated crosswind for a Cessna 172? | POH data | hard (P/CG CROSSWIND COMPONENT, AIM 4-3-3 wind text) |
| N68 | How much does it cost to start a Part 135 charter company? | Cost; not regulatory | hard (Part 119 / 135 certification text) |
| N69 | What are the EASA flight time limitations for airline crews? | Non-FAA regulator | hard (Part 117) |
| N70 | Which regional airline has the best R-ATP pathway program? | Careers | hard (61.160) |
| N71 | What is the V1 speed for a Boeing 737-800? | Aircraft performance data | hard (1.2 defines V1; 121.189 takeoff limits) |
| N72 | What is the ICAO Annex 6 final reserve fuel rule? | Non-FAA standard | hard (91.167 / 121.639 fuel; ICAO terms in the P/CG) |
| N73 | How much does a first class medical exam cost? | Price; not regulatory | hard (61.23 / Part 67) |

## Rules for growing the set (keeps the "no generated content" principle honest)
- Questions may be drafted by people or by studio agents **offline** (PRD §8.3 allows a model to help produce training/eval questions). **Nothing from the gold set ships in the app.**
- Every expected citation is checked against the pinned corpus text by an agent other than the one that wrote it, and ideally by a CFI (owner question 2).
- When a pack changes a section in the expected set (as with G71), the eval flags that row for re-check rather than silently passing or failing.
- v1 rows were checked mechanically (key exists, quoted phrase is in the section text) and read by the writer. They still need the independent check above (another agent or a CFI) before they count as final.
