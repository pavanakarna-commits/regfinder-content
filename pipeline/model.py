"""Step 5: the on-device query encoder (gte-small -> Core ML int8, CPU) + vocab + parity fixtures for Swift.

Outputs:
  build/models/GTESmall.mlpackage, build/models/GTESmall.mlmodelc (int8 weights, fp32 compute; xcrun coremlcompiler)
  build/models/vocab.txt (WordPiece vocab, line i = token id i)
  Tests/Fixtures/tokenizer_fixtures.json  strings -> token ids from the Python (HF fast) tokenizer
  Tests/Fixtures/query_vectors.json       gold queries -> PyTorch embedding (Swift Core ML must reach cosine >= 0.99)
The model returns ONE 384-d vector per query. It cannot produce text (NFR-6).
"""
from __future__ import annotations

import json
import random
import shutil
import subprocess
import sys

import numpy as np

import common as C

CFG = C.CONFIG["embedding"]


def build_encoder():
    import torch
    from transformers import AutoModel, AutoTokenizer

    class Encoder(torch.nn.Module):
        """Minimal BERT forward over the HF weights (spike: transformers 5 mask helpers don't convert)."""

        def __init__(self, hf):
            super().__init__()
            self.m = hf
            c = hf.config
            self.nh, self.hd = c.num_attention_heads, c.hidden_size // c.num_attention_heads

        def bert(self, input_ids, attention_mask):
            e = self.m.embeddings
            pos = torch.cumsum(torch.ones_like(input_ids), dim=1) - 1
            x = e.word_embeddings(input_ids) + e.position_embeddings(pos) + e.token_type_embeddings(torch.zeros_like(input_ids))
            x = e.LayerNorm(x)
            bias = (1.0 - attention_mask[:, None, None, :].to(x.dtype)) * -10000.0
            for layer in self.m.encoder.layer:
                a = layer.attention

                def heads(z):
                    return z.reshape(1, -1, self.nh, self.hd).transpose(1, 2)
                q, k, v = heads(a.self.query(x)), heads(a.self.key(x)), heads(a.self.value(x))
                s = torch.matmul(q, k.transpose(-1, -2)) / (self.hd ** 0.5) + bias
                ctx = torch.matmul(torch.softmax(s, dim=-1), v).transpose(1, 2).reshape(1, -1, self.nh * self.hd)
                x = a.output.LayerNorm(a.output.dense(ctx) + x)
                h = torch.nn.functional.gelu(layer.intermediate.dense(x))
                x = layer.output.LayerNorm(layer.output.dense(h) + x)
            return x

        def forward(self, input_ids, attention_mask):
            h = self.bert(input_ids, attention_mask)
            m = attention_mask.unsqueeze(-1).to(h.dtype)
            v = (h * m).sum(1) / m.sum(1).clamp(min=1e-6)
            return torch.nn.functional.normalize(v, dim=-1)

    tok = AutoTokenizer.from_pretrained(CFG["hf"])
    hf = AutoModel.from_pretrained(CFG["hf"], attn_implementation="eager", dtype=torch.float32).eval()
    return tok, hf, Encoder(hf).eval()


def tokenizer_strings(tok) -> list[str]:
    gold = C.read_json(C.FIXTURES / "goldset.json")
    s = [g["q"] for g in gold["positives"]] + [g["q"] for g in gold["negatives"]]
    spike = json.loads((C.ROOT / "research/spike/scripts/eval_queries.json").read_text())
    s += [q["q"] for q in spike["in_corpus"] + spike["out_of_corpus"]]
    s += [
        "91.155", "§61.57(c)", "14 CFR 91.205(b)", "FAR 91.3", "AIM 5-4-5", "P/CG ceiling", "830.5", "49 CFR 1552.3",
        "61.113(i)", "61.31(i)(1)", "91.215(b)(2)", "VFR wx mins", "BFR", "IPC", "BasicMed", "ELT", "TAA", "ARROW",
        "bottle to throttle", "Mode C veil", "½ statute mile", "“broken,” “overcast,”", "Café naïve résumé", "İstanbul DİKKAT",
        "Straße ß ẞ", "ﬁnal ﬂight", "éclair", "日本語のテキスト", "한국어", "Ελληνικά", "Ωμέγα", "emoji ✈️🛩️ test 😀",
        "tab\tseparated\nnew line\r\nwindows", "zero​width‍joiner", "control\u0007bell\u0000nul", "  leading and trailing  ",
        "", " ", "a" * 150, "supercalifragilisticexpialidocious" * 4, "x" * 99 + " " + "y" * 101, "UPPER lower MiXeD",
        "don't can't won't", "e.g. i.e. U.S.A.", "3,000' AGL / 10,000 MSL", "1/2 SM; 3 SM", "-term \"exact phrase\" OR NOT",
        "A&P IA 100-hr", "ADS-B Out (1090ES)", "Ⅻ Ⅳ ⅳ", "°F ±5 µs", "Ａｒｒｏｗ fullwidth", " nbsp ", "arabic عربى", "עִברִית",
        "क्या", "ไทย", "中文 English 混合", "naïve—em-dash–en-dash", "§§ 91.155 and 91.157", "¿Qué? ¡Sí!", "…ellipsis…",
    ]
    rng = random.Random(42)
    chunks = [json.loads(l) for l in open(C.DATA / "chunks.jsonl")]
    for c in rng.sample(chunks, 6000):
        t = c["text"]
        if len(t) > 300:
            start = rng.randrange(0, len(t) - 300)
            t = t[start:start + 300]
        s.append(t)
    for c in rng.sample(chunks, 300):
        s.append(c["context"] + "\n" + c["text"])  # long inputs exercise truncation
    return s


def main() -> None:
    import coremltools as ct
    import torch
    C.MODELS.mkdir(parents=True, exist_ok=True)
    (C.MODELS / ".keep").touch()
    tok, hf, enc = build_encoder()
    maxlen = CFG["query_max_tokens"]
    with torch.no_grad():
        t = tok(["fuel requirements for IFR flight"], return_tensors="pt")
        ref = hf(**t).last_hidden_state
        err = float((ref - enc.bert(t["input_ids"], t["attention_mask"])).abs().max())
        assert err < 1e-3, err
    # vocab
    vocab = tok.get_vocab()
    inv = sorted(vocab.items(), key=lambda kv: kv[1])
    assert [i for _, i in inv] == list(range(len(inv)))
    (C.MODELS / "vocab.txt").write_text("\n".join(k for k, _ in inv) + "\n")
    tcfg = {"do_lower_case": True, "strip_accents": None, "tokenize_chinese_chars": True, "max_len": maxlen,
            "unk": "[UNK]", "cls": "[CLS]", "sep": "[SEP]", "pad": "[PAD]", "max_input_chars_per_word": 100,
            "model_id": C.CONFIG["embedding"]["id"], "shapes": CFG["shapes"]}
    (C.MODELS / "tokenizer.json").write_text(json.dumps(tcfg, indent=1))
    # tokenizer fixtures
    strs = tokenizer_strings(tok)
    fx = [{"s": s, "ids": tok(s, truncation=True, max_length=maxlen)["input_ids"]} for s in strs]
    C.write_json(C.FIXTURES / "tokenizer_fixtures.json", {"_doc": "pipeline/model.py: HF fast tokenizer ids, truncation 128",
                                                          "model": CFG["hf"], "cases": fx})
    # Core ML
    if "--fixtures-only" not in sys.argv:
        ex = tok(["example query"], padding="max_length", max_length=64, return_tensors="pt")
        with torch.no_grad():
            traced = torch.jit.trace(enc, (ex["input_ids"], ex["attention_mask"]), strict=False)
        shape = ct.EnumeratedShapes(shapes=[[1, s] for s in CFG["shapes"]], default=[1, 64])
        ml = ct.convert(traced, inputs=[ct.TensorType(name="input_ids", shape=shape, dtype=np.int32),
                                        ct.TensorType(name="attention_mask", shape=shape, dtype=np.int32)],
                        outputs=[ct.TensorType(name="embedding")],
                        # FLOAT32 compute: with FLOAT16 the model returns an all-zero vector on iOS 26.4 (every compute
                        # unit; fine on 27.0). The weights stay int8, so the size is unchanged (~32 MB). Lead OK 2026-12-10.
                        compute_precision=ct.precision.FLOAT32,
                        minimum_deployment_target=ct.target.iOS18, convert_to="mlprogram")
        from coremltools.optimize.coreml import OpLinearQuantizerConfig, OptimizationConfig, linear_quantize_weights
        ml8 = linear_quantize_weights(ml, OptimizationConfig(global_config=OpLinearQuantizerConfig(mode="linear_symmetric")))
        ml8.short_description = "gte-small query encoder (int8). Input: token ids. Output: one 384-d embedding vector."
        pkg = C.MODELS / "GTESmall.mlpackage"
        shutil.rmtree(pkg, ignore_errors=True)
        ml8.save(str(pkg))
        out = C.MODELS / "compiled"
        shutil.rmtree(out, ignore_errors=True)
        out.mkdir()
        subprocess.run(["xcrun", "coremlcompiler", "compile", str(pkg), str(out)], check=True, capture_output=True)
        shutil.rmtree(C.MODELS / "GTESmall.mlmodelc", ignore_errors=True)
        shutil.move(str(out / "GTESmall.mlmodelc"), str(C.MODELS / "GTESmall.mlmodelc"))
        shutil.rmtree(out)
        # pin the artifact: the Xcode build refuses any other model (scripts/embed_pack.sh, QA BUG-42)
        import hashlib
        tree = subprocess.run([str(C.ROOT / "scripts/model_hash.sh"), str(C.MODELS / "GTESmall.mlmodelc")],
                              check=True, capture_output=True, text=True).stdout.strip()
        C.write_json(C.ROOT / "pipeline/model.lock.json", {
            "_doc": "pipeline/model.py writes this; scripts/embed_pack.sh refuses build/models if it differs (QA BUG-42: "
                    "a stale fp16 model must never ship).",
            "model": f"{CFG['hf']}, int8 weights, fp32 compute, iOS 18 op set",
            "mlmodelc_tree_sha256": tree,
            "vocab_sha256": hashlib.sha256((C.MODELS / "vocab.txt").read_bytes()).hexdigest()})
    # query vectors (PyTorch reference) for the Swift parity test
    gold = C.read_json(C.FIXTURES / "goldset.json")
    qs = [g["q"] for g in gold["positives"] + gold["negatives"]]
    vecs = []
    with torch.no_grad():
        for q in qs:
            t = tok([CFG["query_prefix"] + q], return_tensors="pt", truncation=True, max_length=maxlen)
            vecs.append([round(float(x), 6) for x in enc(t["input_ids"], t["attention_mask"])[0]])
    C.write_json(C.FIXTURES / "query_vectors.json", {"model": CFG["hf"], "queries": qs, "vectors": vecs})
    print("model + fixtures ok; tokenizer cases:", len(fx))


if __name__ == "__main__":
    main()
