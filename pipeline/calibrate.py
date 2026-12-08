"""Step 6: calibrate + evaluate retrieval with the Python reference search, then write the ranking config
(incl. the weak-match threshold, RES-4) into the pack's meta table. Also exports the citation-jump test list (A2.1).

Weak-match threshold: feature = top dense cosine + 0.15 * query-word coverage of the top-3 dense chunks (spike: AUC
0.975). Calibrated on the spike's 20 out-of-corpus questions ONLY (>= 95% of them at or below the threshold);
the gold set's 10 negatives (N01-N10) stay held out and are reported separately.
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
    labelled = [(k, p) for k in keys if re.match(r"^\d+ CFR \d", k) for p in cp.unit_paths[k]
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
    for g in gold["positives"]:
        r = R.search(cp, g["q"], embed)
        keys = [k for k, _, _ in r["sections"]][:20]
        rk = first_rank(keys, g["expected"])
        ranks.append(rk)
        per.append({"id": g["id"], "q": g["q"], "rank": rk, "top5": keys[:5], "weak_score": round(r["weak_score"], 4)})
    ooc_scores = [R.search(cp, q, embed)["weak_score"] for q in calib_ooc]
    o = np.sort(np.array(ooc_scores))
    thr = float(o[int(np.ceil(0.95 * len(o))) - 1])
    R.RANKING["weak_threshold"] = round(thr, 4)
    neg = []
    for g in gold["negatives"]:
        r = R.search(cp, g["q"], embed)
        neg.append({"id": g["id"], "q": g["q"], "weak_score": round(r["weak_score"], 4), "weak": r["weak_score"] <= thr,
                    "top1": r["sections"][0][0] if r["sections"] else None})
    pos_weak = sum(1 for p in per if p["weak_score"] <= thr)
    n = len(ranks)
    rep = {"R@1": round(sum(1 for r in ranks if r and r <= 1) / n, 3),
           "R@5": round(sum(1 for r in ranks if r and r <= 5) / n, 3),
           "R@10": round(sum(1 for r in ranks if r and r <= 10) / n, 3),
           "weak_threshold": thr, "calibration_ooc_n": len(o),
           "positives_flagged_weak": round(pos_weak / n, 3),
           "gold_negatives_weak_rate": round(sum(1 for x in neg if x["weak"]) / len(neg), 3),
           "misses@5": [p for p in per if not p["rank"] or p["rank"] > 5], "negatives": neg, "per_query": per}
    # persona slices
    by = {}
    for g, rk in zip(gold["positives"], ranks):
        by.setdefault(g["persona"], []).append(rk)
    rep["persona_R@5"] = {k: round(sum(1 for r in v if r and r <= 5) / len(v), 3) for k, v in sorted(by.items())}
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
    w.close()
    print(json.dumps({k: v for k, v in rep.items() if k not in ("per_query", "negatives")}, indent=1))
    print("negatives:", [(x["id"], x["weak"], x["weak_score"]) for x in neg])
    print("citations:", rep_c["cases"], "failed", rep_c["failed"], rep_c["examples"][:5])


if __name__ == "__main__":
    main()
