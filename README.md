# regfinder-content

Public content pipeline for **RegFinder** (iOS): the FAR (eCFR), AIM and Pilot/Controller Glossary, packed into
Ed25519-signed content packs that the app downloads and verifies on the device.

- Sources: eCFR API (ecfr.gov), Federal Register API, faa.gov AIM/P/CG HTML. US Government works, public domain.
- No generated text: packs hold verbatim source text only. Every publish passes automated QA gates and a
  human/QA approval step (label `tier1-approved`).
- The app pins the production public key; packs signed by any other key are rejected.
