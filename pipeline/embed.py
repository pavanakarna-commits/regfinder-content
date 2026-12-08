"""Step 4: build-time chunk embeddings (gte-small) -> build/pack/vectors.bin (int8 + per-vector scale).

Embedding input = passage_prefix + chunk.context + "\n" + chunk.text (heading path in the input only; the
displayed text is always the verbatim chunk). Only changed inputs are re-embedded (cache keyed by SHA-1 of the input).

vectors.bin layout (little endian):
  0  4s  magic "RFV1"
  4  u32 count
  8  u32 dim
  12 u32 reserved (0)
  16 f32[count]        scale per vector (cosine = scale * dot(int8 row, query))
  .. i8[count*dim]     row-major, row i = chunk id i
"""
from __future__ import annotations

import gc
import hashlib
import json
import struct
import time

import numpy as np

import common as C

CFG = C.CONFIG["embedding"]


def passage_text(c: dict) -> str:
    return CFG["passage_prefix"] + f"{c['context']}\n{c['text']}"


def quantize(E: np.ndarray) -> tuple[np.ndarray, np.ndarray]:
    m = np.abs(E).max(axis=1)
    m[m == 0] = 1.0
    scale = (m / 127.0).astype(np.float32)
    Q = np.clip(np.rint(E / scale[:, None]), -127, 127).astype(np.int8)
    return Q, scale


def main() -> None:
    import torch
    from sentence_transformers import SentenceTransformer
    chunks = [json.loads(l) for l in open(C.DATA / "chunks.jsonl")]
    texts = [passage_text(c) for c in chunks]
    keys = [hashlib.sha1(t.encode()).hexdigest() for t in texts]
    cache_p = C.DATA / "emb_cache.npz"
    cache: dict[str, np.ndarray] = {}
    if cache_p.exists():
        z = np.load(cache_p)
        cache = dict(zip(z["keys"].tolist(), z["vecs"]))
    todo = [i for i, k in enumerate(keys) if k not in cache]
    dev = "mps" if torch.backends.mps.is_available() else "cpu"
    t0 = time.time()
    if todo:
        m = SentenceTransformer(CFG["hf"], device=dev)
        m.max_seq_length = CFG["max_seq_length"]
        # longest first keeps padding low
        order = sorted(todo, key=lambda i: -len(texts[i]))
        E = m.encode([texts[i] for i in order], batch_size=32, normalize_embeddings=True, show_progress_bar=False,
                     convert_to_numpy=True)
        for i, v in zip(order, E):
            cache[keys[i]] = v.astype(np.float32)
        del m
        gc.collect()
    dt = time.time() - t0
    E = np.stack([cache[k] for k in keys]).astype(np.float32)
    np.savez(cache_p, keys=np.array(list(cache.keys())), vecs=np.stack(list(cache.values())).astype(np.float32))
    np.save(C.DATA / "emb.f32.npy", E)
    Q, scale = quantize(E)
    with open(C.PACK / "vectors.bin", "wb") as f:
        f.write(struct.pack("<4sIII", b"RFV1", E.shape[0], E.shape[1], 0))
        f.write(scale.astype("<f4").tobytes())
        f.write(Q.tobytes())
    deq = Q.astype(np.float32) * scale[:, None]
    cos = (deq * E).sum(1) / np.linalg.norm(deq, axis=1)
    rep = {"model": CFG["hf"], "n": int(E.shape[0]), "dim": int(E.shape[1]), "embedded_now": len(todo), "seconds": round(dt, 1),
           "device": dev, "int8_cos_min": round(float(cos.min()), 5), "int8_cos_mean": round(float(cos.mean()), 6),
           "vectors_bytes": (C.PACK / "vectors.bin").stat().st_size}
    C.write_json(C.REPORTS / "embed.json", rep)
    print(rep)


if __name__ == "__main__":
    main()
