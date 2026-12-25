"""Step 8: write pack facts into meta, build the canonical pack manifest, sign it with Ed25519.

  build/pack/manifest.json   canonical JSON (sorted keys, no whitespace): pack facts, documents, calendar, changes,
                             sources snapshot, files[] (amendments.json is one of the files)
  build/pack/manifest.sig    base64 Ed25519 signature over the exact manifest bytes
  pipeline/pack.lock.json    (committed) manifest SHA-256 + key id: the Xcode build refuses any other bundled pack
  key_map                    optional (BUG-95): keymap.py step's map from the previous prod pack, appended to that
                             pack's steps. Needs build/reports/key_map_step.json computed for this corpus.

Keys
  --key PEM        sign with this key. If its public half equals the production key pinned in
                   Sources/Support/PackKeys.swift the key id is "prod-<sha12>", otherwise "dev-<sha12>".
  (default)        the DEV key in build/keys/dev_ed25519.pem (generated on first run; git-ignored). DEBUG builds trust
                   it via the generated Sources/Support/PackKeysDev.swift; Release builds never do.
  --unsigned       write manifest.json only (CI build job: the publish job signs after approval).
Refuses to sign unless qa.json passed for this exact corpus.sqlite.

Usage: python pipeline/sign.py [--pack-version N] [--key PEM | --unsigned] [--previous-version N]
"""
from __future__ import annotations

import base64
import datetime as dt
import hashlib
import json
import re
import sqlite3
import sys
import time

from cryptography.hazmat.primitives import serialization
from cryptography.hazmat.primitives.asymmetric.ed25519 import Ed25519PrivateKey

import common as C
import keymap as KM

CAL_OVERRIDES = C.PIPE / "calendar_overrides.json"


def arg(name: str, default=None):
    return sys.argv[sys.argv.index(name) + 1] if name in sys.argv else default


def load_key(path: str | None) -> Ed25519PrivateKey:
    if path:
        from pathlib import Path
        return serialization.load_pem_private_key(Path(path).read_bytes(), password=None)
    C.KEYS.mkdir(parents=True, exist_ok=True)
    p = C.KEYS / "dev_ed25519.pem"
    if not p.exists():
        k = Ed25519PrivateKey.generate()
        p.write_bytes(k.private_bytes(serialization.Encoding.PEM, serialization.PrivateFormat.PKCS8, serialization.NoEncryption()))
        p.chmod(0o600)
    return serialization.load_pem_private_key(p.read_bytes(), password=None)


def pinned_production_keys() -> set[str]:
    """The production and backup public keys pinned in the app (either may sign a production pack)."""
    s = (C.ROOT / "Sources" / "Support" / "PackKeys.swift").read_text()
    return {k for k in re.findall(r'(?:production|backup)PublicKey = "([^"]*)"', s) if k}


def key_id_for(pub: bytes) -> str:
    b64 = base64.b64encode(pub).decode()
    prefix = "prod" if b64 in pinned_production_keys() else "dev"
    return f"{prefix}-" + hashlib.sha256(pub).hexdigest()[:12]


def us_date(s: str) -> str | None:
    """M/D/YY or M/D/YYYY -> ISO, or None if not a valid date."""
    m = re.fullmatch(r"(\d{1,2})/(\d{1,2})/(\d{2}|\d{4})", s.strip())
    if not m:
        return None
    y = int(m.group(3))
    y = y + 2000 if y < 100 else y
    try:
        return dt.date(y, int(m.group(1)), int(m.group(2))).isoformat()
    except ValueError:
        return None


def calendar(src: dict) -> list[dict]:
    """AIM/P/CG publication calendar (UPD-8). From the FAA schedule table, validated; typos are only fixed through
    pipeline/calendar_overrides.json (reviewed, with a reason). Editions from the installed one onward. AIRAC effective
    time 0901 UTC (DECISIONS). 'published' = the FAA publications page links that edition (evidence for UPD-9 red)."""
    ov = C.read_json(CAL_OVERRIDES)["overrides"] if CAL_OVERRIDES.exists() else {}
    posted = {us_date(d) for d in src["aim"].get("posted_editions", [])}
    cur = us_date(src["aim"]["aim_edition"]["effective"])
    out, anomalies = [], []
    for r in src["aim"]["schedule"]:
        if not re.match(r"^(Basic|Change)", r["edition"]):
            continue
        if not re.search(r"\d", r["cutoff"] + r["effective"]):
            continue  # the table's own header row ("Basic or Change | Cutoff Date … | Effective Date …")
        eff = us_date(r["effective"])
        fix = ov.get(f"{r['edition']}|{r['cutoff']}")
        if fix and r["effective"] == fix["raw"]:
            eff = us_date(fix["effective"])
        if eff is None:
            anomalies.append(r)
            continue
        if cur and eff < cur:
            continue
        label = "AIM Basic" if r["edition"].startswith("Basic") else f"AIM {r['edition']}"
        out.append({"docs": ["AIM", "PCG"], "edition": label, "effective": eff, "activates_at": f"{eff}T09:01:00Z",
                    "published": eff in posted, "installed": eff == cur})
    if anomalies:
        raise SystemExit(f"calendar anomalies need a reviewed override in {CAL_OVERRIDES.name}: {anomalies}")
    return out


def recent_changes(con: sqlite3.Connection, src: dict, days: int = 60) -> list[dict]:
    """'What's new' facts: CFR sections the eCFR versioner lists as amended in the `days` before the pack date."""
    keys = {k for (k,) in con.execute("SELECT key FROM node WHERE key IS NOT NULL")}
    out = []
    raw = C.DATA / "ecfr" / "raw"
    for p in src["ecfr"]["parts"]:
        f = raw / f"versions-{p['title']}-{p['part']}.json"
        if not f.exists():
            continue
        since = (dt.date.fromisoformat(p["date"]) - dt.timedelta(days=days)).isoformat()
        for v in json.loads(f.read_text())["content_versions"]:
            if v["type"] != "section" or v["amendment_date"] < since or v["amendment_date"] > p["date"]:
                continue
            key = f"{p['title']} CFR {v['identifier']}"
            if key in keys:
                out.append({"key": key, "amended": v["amendment_date"], "removed": bool(v.get("removed")),
                            "substantive": bool(v.get("substantive"))})
    uniq = {(c["key"], c["amended"]): c for c in out}
    return sorted(uniq.values(), key=lambda c: (c["amended"], c["key"]), reverse=True)


def main() -> int:
    db = C.PACK / "corpus.sqlite"
    version = int(arg("--pack-version", 1))
    previous = arg("--previous-version")
    unsigned = "--unsigned" in sys.argv
    key = None if unsigned else load_key(arg("--key"))
    if key is not None:
        pub = key.public_key().public_bytes(serialization.Encoding.Raw, serialization.PublicFormat.Raw)
        key_id = key_id_for(pub)
    else:
        pub, key_id = b"", "unsigned"
    src = C.read_json(C.DATA / "sources.json")
    con = sqlite3.connect(db)
    docs = [dict(zip([d[0] for d in con.execute("SELECT * FROM document").description], r))
            for r in con.execute("SELECT * FROM document ORDER BY sort")]
    created = time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())
    facts = {"pack_version": str(version), "schema": str(C.CONFIG["pack"]["schema"]), "created_at": created,
             "embedding_model_id": C.CONFIG["embedding"]["id"]}
    con.execute("DELETE FROM meta WHERE key='signing_key_id'")  # the key id lives in the signed manifest only
    con.executemany("INSERT OR REPLACE INTO meta VALUES (?,?)", list(facts.items()))
    con.commit()
    con.execute("VACUUM")
    con.close()
    import qa as QA  # the gates run on the final corpus bytes
    if QA.main() != 0:
        print("QA failed: refusing to sign")
        return 1
    qa = C.read_json(C.REPORTS / "qa.json")
    assert qa["corpus_sha256"] == C.sha256_file(db)
    con = sqlite3.connect(f"file:{db}?mode=ro", uri=True)
    n_chunks = con.execute("SELECT COUNT(*) FROM chunk").fetchone()[0]
    ranking = json.loads(con.execute("SELECT value FROM meta WHERE key='ranking'").fetchone()[0])
    changes = recent_changes(con, src)
    con.close()
    files = []
    for p in sorted(C.PACK.rglob("*")):
        if p.is_file() and not p.name.startswith(("manifest", ".")):
            rel = p.relative_to(C.PACK).as_posix()
            files.append({"name": rel, "sha256": C.sha256_file(p), "bytes": p.stat().st_size})
    t = src["ecfr"]["titles"]
    con2 = sqlite3.connect(f"file:{db}?mode=ro", uri=True)
    has_pw = con2.execute("SELECT 1 FROM sqlite_master WHERE name='pathways'").fetchone() is not None
    pw_rows = con2.execute("SELECT id, version, needs_recheck FROM pathways ORDER BY sort").fetchall() if has_pw else []
    con2.close()
    # schema stays 1 (1.0.0 (1) rejects schema > 1); additive content is announced by schema_minor (SPEC-2 §5.2)
    m = {"schema": C.CONFIG["pack"]["schema"], "schema_minor": C.CONFIG["pack"].get("schema_minor", 0), "pack_version": version,
         "pathways": {"count": len(pw_rows), "versions": {r[0]: r[1] for r in pw_rows},
                      "needs_recheck": [r[0] for r in pw_rows if r[2]]},
         "previous_pack_version": int(previous) if previous else None, "created_at": created,
         "activates_at": None, "min_app_version": C.CONFIG["pack"]["min_app_version"],
         "embedding_model_id": C.CONFIG["embedding"]["id"], "chunks": n_chunks,
         "weak_match_threshold": ranking["weak_threshold"], "signing_key_id": key_id, "tier": 1,
         "documents": [{"id": d["id"], "short_name": d["short_name"], "edition_label": d["edition_label"],
                        "effective_date": d["effective_date"], "up_to_date_as_of": d["up_to_date_as_of"],
                        "last_amended": d["last_amended"], "source_url": d["source_url"], "source_sha256": d["source_sha256"]}
                       for d in docs],
         "sources": {"fetched_at": src.get("fetched_at"),
                     "ecfr": {k: {"up_to_date_as_of": v["up_to_date_as_of"], "latest_amended_on": v["latest_amended_on"],
                                  "latest_issue_date": v.get("latest_issue_date")}
                              for k, v in t.items()},
                     "aim": src["aim"]["aim_edition"], "pcg": src["aim"]["pcg_edition"]},
         "calendar": calendar(src), "changes": changes,
         "qa": {k: v["pass"] for k, v in qa["gates"].items()}, "files": files}
    # BUG-95: where saved items' keys went since earlier packs (keymap.py). Optional and additive: builds 1.0.0 (1)-(5)
    # decode the manifest with Swift's synthesized Decodable, which ignores unknown keys.
    km = KM.manifest_field(C.REPORTS / "key_map_step.json", version, db)
    if km:
        m["key_map"] = km
    body = json.dumps(m, sort_keys=True, separators=(",", ":"), ensure_ascii=False).encode()
    (C.PACK / "manifest.json").write_bytes(body)
    sig_p = C.PACK / "manifest.sig"
    if key is None:
        sig_p.unlink(missing_ok=True)
        print(json.dumps({"unsigned": True, "pack_version": version, "files": len(files)}))
        return 0
    sig_p.write_bytes(base64.b64encode(key.sign(body)))
    lock = {"_doc": "pipeline/sign.py. The Xcode build copies build/pack into the app only if its manifest matches.",
            "pack_version": version, "manifest_sha256": hashlib.sha256(body).hexdigest(), "signing_key_id": key_id,
            "public_key_b64": base64.b64encode(pub).decode(), "files": len(files),
            "bytes": sum(f["bytes"] for f in files), "created_at": created}
    C.write_json(C.PIPE / "pack.lock.json", lock)
    if key_id.startswith("dev-"):
        (C.ROOT / "Sources" / "Support" / "PackKeysDev.swift").write_text(
            "// Generated by pipeline/sign.py: public half of THIS checkout's DEV pack-signing key (private key in build/keys).\n"
            "// Trusted by DEBUG builds only (PackTrust); Release builds reject dev-signed packs.\n"
            "enum PackKeysDev {\n"
            f'    static let keyID = "{key_id}"\n'
            f'    static let publicKey = "{base64.b64encode(pub).decode()}"\n'
            "}\n")
    print(json.dumps(lock, indent=1))
    return 0


if __name__ == "__main__":
    sys.exit(main())
