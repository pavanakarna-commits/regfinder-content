"""QA gate G13: no raised or lowered style may crash an app that is already installed.

Protects RegFinder 1.0.0 builds 1 to 6. Their SpokenText.make turns every "sup" and "sub" style of a block into
max(0, start - offset)..<min(count, end - offset) for the piece of text it speaks, before it looks at whether the range is
empty. A style that lies wholly outside the piece gives a reversed range, and Swift stops the app. Pieces are:

  builds 1-6   the block's text, or its text after the paragraph label (PassageText.split)
  builds 3-6   on a pathway card or its arrival in the Reader, every highlight and every stretch between highlights

Pack 24 made V-speed subscripts "sub" and broke ten blocks that P33 highlights. So the pack gives lowered text that isn't part
of a fraction as "i" (inline_text.py), and this replays the arithmetic on every block.

Can go when no build up to 6 can still load new packs (the manifest's minimum app version is above 1.0.0 (6)), and every
supported build checks the order of the range. Until then an app fix doesn't help: installed apps get new packs.

  python pipeline/old_apps.py [--pack DIR]     exit 1 on any finding; report in build/reports/old_apps.json
"""
from __future__ import annotations

import json
import sqlite3
import sys
from pathlib import Path

import common as C

SPOKEN = ("sup", "sub")  # the styles SpokenText.make reads


def body_offset(text: str, label_len: int) -> int:
    """PassageText.split: the passage starts after the label and the spaces behind it."""
    n = label_len
    while 0 < n < len(text) and text[n] == " ":
        n += 1
    return n


def pieces(n: int, offset: int, marks: list[tuple[int, int]]) -> list[tuple[int, int]]:
    """BlockRow.answerSpeech: the parts of block text [offset, n) that are spoken one by one, block-relative."""
    count = n - offset
    runs = [(max(0, a - offset), min(count, max(0, b - offset))) for a, b in marks]
    runs = sorted((a, b) for a, b in runs if a < b)
    if not runs:
        return [(offset, n)]
    out, i = [], 0
    for a, b in runs:
        if a < i:
            continue
        if a > i:
            out.append((i, a))
        out.append((a, b))
        i = b
    if i < count:
        out.append((i, count))
    return [(a + offset, b + offset) for a, b in out]


def reversed_range(style: list, a: int, b: int) -> bool:
    """SpokenText.make on the piece [a, b): is lower bound > upper bound?"""
    return max(0, style[0] - a) > min(b - a, style[1] - a)


def block_findings(text: str, label_len: int, styles: list, groups: dict[str, list[tuple[int, int]]]) -> list[dict]:
    """`groups`: the sets of highlights that can be drawn together, by name."""
    spoken = [s for s in styles if s[2] in SPOKEN]
    out = []
    for offset in sorted({0, body_offset(text, label_len)}):
        for who, marks in [("", []), *groups.items()]:
            for a, b in pieces(len(text), offset, marks):
                bad = [s for s in spoken if reversed_range(s, a, b)]
                if bad:
                    out.append({"highlights": who, "offset": offset, "piece": [a, b], "styles": bad})
    return out


def check(con) -> dict:
    groups: dict[int, dict[str, list[tuple[int, int]]]] = {}
    for bid, pw, node, a, b in con.execute('SELECT block_id, pathway_id, node_id, start, "end" FROM pathway_span WHERE cell_row IS NULL'):
        g = groups.setdefault(bid, {})
        # the card and the Reader draw one node's highlights; the whole pathway's and each alone are checked too
        for who in (f"{pw} {node}", pw, f"{pw} {node} {a}-{b}"):
            g.setdefault(who, []).append((a, b))
    findings, lowered, blocks = [], [], 0
    for bid, key, path, n, text, styles in con.execute("SELECT b.id, n.key, b.path, b.label_len, b.text, b.styles FROM block b "
                                                       "JOIN node n ON n.id = b.node_id WHERE b.styles IS NOT NULL ORDER BY b.id"):
        st = json.loads(styles)
        if not any(s[2] in SPOKEN for s in st):
            continue
        blocks += 1
        bad = block_findings(text, n or 0, st, groups.get(bid, {}))
        if bad:
            findings.append({"key": key, "path": path, "crashes": len(bad), "first": bad[0]})
        # "sub" is only for a fraction's denominator; other lowered text is "i"
        lowered += [{"key": key, "path": path, "text": text[s[0]:s[1]]} for s in st
                    if s[2] == "sub" and text[:s[0]].rstrip()[-1:] not in ("/", "\u2044")]
    return {"pass": not findings and not lowered, "protects": "1.0.0 (1) to 1.0.0 (6)", "blocks_with_marks": blocks,
            "highlighted_blocks": len(groups), "findings": findings, "lowered_not_a_fraction": lowered}


def main() -> None:
    pack = Path(sys.argv[sys.argv.index("--pack") + 1]) if "--pack" in sys.argv else C.PACK
    r = check(sqlite3.connect(f"file:{(pack / 'corpus.sqlite').resolve()}?mode=ro", uri=True))
    C.write_json(C.REPORTS / "old_apps.json", r)
    print(json.dumps({k: (len(v) if isinstance(v, list) else v) for k, v in r.items()}))
    for f in r["findings"][:20] + r["lowered_not_a_fraction"][:5]:
        print(" ", json.dumps(f, ensure_ascii=False)[:300])
    sys.exit(0 if r["pass"] else 1)


if __name__ == "__main__":
    main()
