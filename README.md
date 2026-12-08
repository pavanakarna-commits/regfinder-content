# regfinder-content

Public content pipeline for **RegFinder** (iOS): the FAR (eCFR), AIM and Pilot/Controller Glossary, packed into
Ed25519-signed content packs that the app downloads and verifies on the device.

- Sources: eCFR API (ecfr.gov), Federal Register API, faa.gov AIM/P/CG HTML. US Government works, public domain.
- No generated text: packs hold verbatim source text only. Every publish passes automated QA gates and a
  human/QA approval step (label `tier1-approved`).
- The app pins the production public key; packs signed by any other key are rejected.

## How it runs

| Workflow | When | What |
|---|---|---|
| `watch` | 06:17 and 18:17 UTC | A few small requests (eCFR titles, Federal Register rules, AIM/P/CG headers, FAA publications page), 2 s apart. On a change it records `state/watch.json` and starts `build`. |
| `build` | on demand / from `watch` | Fetch, parse, pack, embed (cached), calibrate, QA gates, gold set (R@5 ≥ 0.90), unsigned manifest. Uploads the pack as an artifact and opens a PR with the QA report. Never publishes. |
| `publish` | PR labelled `tier1-approved` by the repo owner | Signs with `REGFINDER_PACK_KEY` (production key, pinned in the app), creates the Release (raw-DEFLATE assets named by SHA-256) and the signed index at `v1/manifest.json` on Pages. A manual `dev` run signs with the dev key and publishes to `dev/v1/` only (DEBUG builds; Release builds reject it). |

The pipeline code is synced from the app repository (`scripts/sync_content_repo.sh`). GitHub-hosted runners reach
eCFR, the Federal Register and faa.gov directly (probe run on 2026-12-08), so no self-hosted fallback is used.
