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

## Saved-item key map (BUG-95)

A new AIM/P/CG edition can rename a P/CG term or renumber AIM paragraphs (and reuse a number for a different
paragraph). The app keys highlights, notes, bookmarks and history by unit key, so each pack's signed manifest carries an
optional `key_map`, computed by `build` against the current prod pack (`pipeline/prevpack.py`, `pipeline/keymap.py`):

```json
"key_map": {"format": 1, "baseline": 18,
            "steps": [{"from": 18, "to": 19, "map": {"P/CG OLD NAME": "P/CG NEW NAME", "AIM 5-4-7": "AIM 5-4-8",
                                                      "AIM 5-4-12": null}}]}
```

- Only confident changes are listed; anything uncertain has no entry (the app shows "Not in this edition"). `null`
  means the key still exists but now names a different unit.
- `steps` accumulate from pack to pack. Each step is one simultaneous lookup (entries in one step never chain).
- `baseline` is the pack this one was diffed against; `publish` refuses a prod pack whose baseline isn't the
  channel's current pack.
- The field is additive: app builds that don't know it ignore it.
- `pipeline/fidelity.py` gates every build (G4b): every number and word of the raw eCFR XML and FAA HTML, in source order,
  must be in the pack unchanged. It doesn't use the parsers. `pipeline/inline_text.py` writes out what the sources say only
  in markup: mixed fractions ("1 1/4"), superscript marks and exponents ("123.400¹", "10⁻⁵"), line breaks.
- `pipeline/old_apps.py` gates every build (G13): it replays how builds 1.0.0 (1)-(6) speak raised and lowered text around
  pathway highlights, and fails if a style would stop them. Lowered text is italic unless it is a fraction's denominator.
- `pipeline/saved_keys.py` gates every build: it lists where builds 1.0.0 (1)-(5) (which don't read the map) would
  send saved items differently. Each finding needs a reviewed entry in `pipeline/saved_keys_reviewed.json`.
