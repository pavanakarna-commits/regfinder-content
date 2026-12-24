"""Step 6: calibrate + evaluate retrieval with the Python reference search, then write the ranking config
(incl. the weak-match threshold, RES-4) into the pack's meta table, and the curated-pathway question vectors and
routing thresholds (SPEC-2 §6.1). Also exports the citation-jump test list (A2.1).

Weak-match threshold: feature = top dense cosine + coverage_weight * query-word coverage of the top-3 dense chunks
(spike: AUC 0.975). Calibrated on the spike's 20 out-of-corpus questions plus the gold set's DEV negatives (>= 95% of
them at or below the threshold). Held-out rows (split "holdout") are never used for calibration; they are scored
and reported separately.
"""
from __future__ import annotations

import json
import random
import re

import numpy as np

import common as C
import refsearch as R


def match(sec: str, exp: str) -> bool:
    sec = re.sub(r" \(\d+\)$", "", sec)
    if exp.startswith("part:"):
        _, t, p = exp.split(":")
        return sec.startswith(f"{t} CFR {p}.")
    if exp.startswith("P/CG "):
        return sec.upper().rstrip(" -:") == exp.upper()
    return sec == exp


def first_rank(keys: list[str], expected: list[str]) -> int | None:
    for i, k in enumerate(keys):
        if any(match(k, e) for e in expected):
            return i + 1
    return None


def citation_cases(cp: R.Corpus) -> list[dict]:
    rng = random.Random(7)
    keys = list(cp.unit_paths)
    cases = []
    for k in keys:
        if m := re.match(r"^(\d+) CFR (\d+\.\d+[a-z]?)$", k):
            cases.append({"input": m.group(2) if m.group(1) == "14" or m.group(2).split(".")[0] in R.T49 else k,
                          "target": k, "path": ""})
        elif m := re.match(r"^AIM (\d+-\d+-\d+)$", k):
            cases.append({"input": f"AIM {m.group(1)}", "target": k, "path": ""})
    # sorted: unit_paths holds sets, whose order changes with PYTHONHASHSEED, so the sample (and G2) was not repeatable
    labelled = [(k, p) for k in keys if re.match(r"^\d+ CFR \d", k) for p in sorted(cp.unit_paths[k])
                if p and re.fullmatch(r"(\([a-zA-Z0-9]+\))+", p)]
    for k, p in rng.sample(labelled, 100):
        cases.append({"input": k.split(" CFR ")[1] + p, "target": k, "path": p})
    pcg = [k for k in keys if k.startswith("P/CG ") and not re.search(r" \(\d+\)$", k)]
    for k in rng.sample(pcg, 50):
        cases.append({"input": "P/CG " + k[5:].lower(), "target": k, "path": None})
    # (i) letter vs roman: both kinds must resolve to their own paragraph
    for k, p in [("14 CFR 61.113", "(i)"), ("14 CFR 61.31", "(i)"), ("14 CFR 61.31", "(i)(1)")]:
        cases.append({"input": k[7:] + p, "target": k, "path": p})
    return cases


def main() -> None:
    from sentence_transformers import SentenceTransformer
    cfg = C.CONFIG["embedding"]
    model = SentenceTransformer(cfg["hf"], device="cpu")
    model.max_seq_length = cfg["query_max_tokens"]

    def embed(t: str) -> np.ndarray:
        return model.encode([cfg["query_prefix"] + t], normalize_embeddings=True)[0].astype(np.float32)

    cp = R.Corpus()
    gold = C.read_json(C.FIXTURES / "goldset.json")
    spike = json.loads((C.ROOT / "research/spike/scripts/eval_queries.json").read_text())
    calib_ooc = [q["q"] for q in spike["out_of_corpus"]]
    per, ranks = [], []
    dev_pos = [g for g in gold["positives"] if g.get("split", "dev") == "dev"]
    hold_pos = [g for g in gold["positives"] if g.get("split") == "holdout"]
    dev_neg = [g for g in gold["negatives"] if g.get("split", "dev") == "dev"]
    for g in dev_pos + hold_pos:
        r = R.search(cp, g["q"], embed)
        keys = [k for k, _, _ in r["sections"]][:20]
        rk = first_rank(keys, g["expected"])
        ranks.append(rk)
        per.append({"id": g["id"], "q": g["q"], "rank": rk, "top5": keys[:5], "weak_score": round(r["weak_score"], 4)})
    # the threshold must flag >= 95% of the spike's out-of-corpus questions AND >= 95% of the gold DEV negatives (NFR-6)
    ooc = np.sort(np.array([R.search(cp, q, embed)["weak_score"] for q in calib_ooc]))
    devn = np.sort(np.array([R.search(cp, g["q"], embed)["weak_score"] for g in dev_neg]))
    o = np.sort(np.concatenate([ooc, devn]))
    thr = max(float(a[int(np.ceil(0.95 * len(a))) - 1]) for a in (ooc, devn))
    R.RANKING["weak_threshold"] = round(thr, 4)
    neg = []
    for g in gold["negatives"]:
        r = R.search(cp, g["q"], embed)
        neg.append({"id": g["id"], "q": g["q"], "weak_score": round(r["weak_score"], 4), "weak": r["weak_score"] <= thr,
                    "top1": r["sections"][0][0] if r["sections"] else None, "split": g.get("split", "dev")})
    pos_weak = sum(1 for p in per if p["weak_score"] <= thr)
    nd = len(dev_pos)

    def recall(rs, k):
        return round(sum(1 for r in rs if r and r <= k) / max(1, len(rs)), 3)

    def flag_rate(split):
        xs = [x for x in neg if x["split"] == split]
        return round(sum(1 for x in xs if x["weak"]) / max(1, len(xs)), 3)

    dev_ranks, hold_ranks = ranks[:nd], ranks[nd:]

    def split_report(rs, split):
        xs = [x for x in neg if x["split"] == split]
        return {"n": len(rs), "R@1": recall(rs, 1), "R@5": recall(rs, 5), "R@10": recall(rs, 10),
                "negatives": len(xs), "negatives_flagged": sum(1 for x in xs if x["weak"])}

    rep = {"gold_set_sha256": C.sha256_file(C.FIXTURES / "goldset.json"), "calibrated_on": "dev negatives + spike out-of-corpus only",
           "dev": split_report(dev_ranks, "dev"), "holdout": split_report(hold_ranks, "holdout"),"R@1": recall(dev_ranks, 1), "R@5": recall(dev_ranks, 5), "R@10": recall(dev_ranks, 10),
           "split": "dev (gates); held-out reported separately",
           "holdout_R@5": recall(hold_ranks, 5), "holdout_negatives_weak_rate": flag_rate("holdout"),
           "weak_threshold": thr, "calibration_n": len(o),
           "positives_flagged_weak": round(pos_weak / len(per), 3),
           "gold_negatives_weak_rate": flag_rate("dev"),
           "misses@5": [p for p in per[:nd] if not p["rank"] or p["rank"] > 5], "negatives": neg, "per_query": per}
    # persona slices (dev)
    by = {}
    for g, rk in zip(dev_pos, dev_ranks):
        by.setdefault(g["persona"], []).append(rk)
    rep["persona_R@5"] = {k: recall(v, 5) for k, v in sorted(by.items())}
    C.write_json(C.REPORTS / "eval_python.json", rep)
    C.write_json(C.FIXTURES / "reference_eval.json", {"_doc": "pipeline/calibrate.py (Python reference path, PyTorch query vectors)",
                                                      **{k: v for k, v in rep.items() if k not in ("per_query",)},
                                                      "per_query": [{k: p[k] for k in ("id", "rank", "top5")} for p in per]})
    # citation-jump list (A2.1) and its self-check with the reference parser
    cases = citation_cases(cp)
    bad = []
    for c in cases:
        r = R.parse_citation(cp, c["input"])
        ok = r is not None and r["target"] == c["target"] and (c["path"] is None or r.get("path", "") == c["path"])
        if not ok:
            bad.append({"case": c, "got": r})
    C.write_json(C.FIXTURES / "citations_corpus.json", {"_doc": "pipeline/calibrate.py: every CFR section + AIM paragraph, "
                                                        "100 random paragraph paths, 50 P/CG terms (SPEC A2.1)", "cases": cases})
    rep_c = {"cases": len(cases), "failed": len(bad), "examples": bad[:20]}
    C.write_json(C.REPORTS / "citations_python.json", rep_c)
    # ranking config into the pack
    con = cp.con
    con.close()
    import sqlite3
    w = sqlite3.connect(C.PACK / "corpus.sqlite")
    w.execute("INSERT OR REPLACE INTO meta VALUES ('ranking', ?)", (json.dumps(R.RANKING, sort_keys=True),))
    w.commit()
    # curated pathways (SPEC-2 §6.1): question vectors + routing threshold/margin, calibrated on the pathway gold set's
    # DEV split (held-out reported only). Same query-style embedding as the app's encoder.
    import pathways as PW
    if w.execute("SELECT 1 FROM sqlite_master WHERE name='pathways'").fetchone():
        n_vec = PW.embed_into(w, embed)
        # keep the shipped routing wherever it is still optimal on dev (same rule as scripts/dev_pathway_pack.py)
        kp = C.PIPE / "pathway_routing_keep.json"
        keep = {k: v for k, v in C.read_json(kp).items() if not k.startswith("_")} if kp.exists() else None
        prep = PW.calibrate(w, embed, C.FIXTURES / "pathway_gold.json", C.FIXTURES / "goldset.json", keep=keep)
        prep["kept"] = {k: prep.get(k) == keep.get(k) for k in keep} if keep else None
        prep["vectors"] = n_vec
        C.write_json(C.REPORTS / "pathway_routing.json", prep)
        print("pathway routing:", json.dumps(prep))
    w.close()
    print(json.dumps({k: v for k, v in rep.items() if k not in ("per_query", "negatives")}, indent=1))
    print("negatives:", [(x["id"], x["weak"], x["weak_score"]) for x in neg])
    print("citations:", rep_c["cases"], "failed", rep_c["failed"], rep_c["examples"][:5])


if __name__ == "__main__":
    main()
