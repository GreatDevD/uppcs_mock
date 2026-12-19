"""Extract body lines and footnotes from the official Constitution PDF.

Usage: python3 -I coi_extract.py <pdf> <out.json>
Output: list of pages: {"page": n, "body": [{"x0","x1","y","text","size"}], "notes": {key: text}}
Footnote markers in body text become {{fn:KEY}} (KEY = page-local number or '*' run).
"""
import json
import re
import sys

import fitz

pdf, out = sys.argv[1], sys.argv[2]
doc = fitz.open(pdf)
FIRST, LAST = 32, 381  # Preamble .. end of Twelfth Schedule (1-based)
pages = []
for pno in range(FIRST - 1, LAST):
    page = doc[pno]
    sep = None
    for d in page.get_drawings():
        r = d["rect"]
        if 270 <= r.width <= 279 and r.height < 3 and r.y0 > 60:
            sep = r.y0 if sep is None else max(sep, r.y0)
    body, notes_lines = [], []
    for b in page.get_text("dict")["blocks"]:
        for l in b.get("lines", []):
            for s in l["spans"]:
                s["text"] = s["text"].replace("\uf02a", "*").replace("\u2217", "*")
            spans = [s for s in l["spans"] if s["text"].strip() or s["text"] == " "]
            if not spans or not "".join(s["text"] for s in spans).strip():
                continue
            y = l["bbox"][1]
            # page number at the bottom centre
            txt = "".join(s["text"] for s in spans).strip()
            if re.fullmatch(r"\d{1,3}", txt) and y > 470:
                continue
            if sep is not None and y > sep:
                if re.fullmatch(r"\d{1,3}", txt):
                    continue
                notes_lines.append((y, l["bbox"][0], spans))
                continue
            main = max((s["size"] for s in spans if s["text"].strip()), default=9)
            parts = []
            for s in spans:
                t = s["text"]
                if s["size"] <= 6.6 and re.fullmatch(r"\s*(\d{1,2}|\*{1,4}|∗{1,4})\s*", t) and main >= 7.5:
                    parts.append("{{fn:%s}}" % t.strip().replace("∗", "*"))
                else:
                    parts.append(t)
            text = "".join(parts)
            body.append({"x0": round(l["bbox"][0], 1), "x1": round(l["bbox"][2], 1), "y": round(y, 1),
                         "text": text, "size": round(main, 1)})
    # merge body lines that share a baseline (e.g. table cells, split spans)
    body.sort(key=lambda r: (round(r["y"] / 2.5), r["x0"]))
    merged = []
    for r in body:
        if merged and abs(merged[-1]["y"] - r["y"]) < 2.5:
            gap = r["x0"] - merged[-1]["x1"]
            merged[-1]["text"] += ("    " if gap > 15 else (" " if gap > 1.5 else "")) + r["text"]
            merged[-1]["x1"] = r["x1"]
        else:
            merged.append(dict(r))
    # footnotes: a new note starts with "N." / "N " / "*" at the left edge
    notes, cur = {}, None
    notes_lines.sort(key=lambda t: (round(t[0] / 2.5), t[1]))
    for y, x0, spans in notes_lines:
        t = "".join(s["text"] for s in spans).replace("∗", "*").strip()
        m = re.match(r"^(\d{1,2})\s*\.?\s+(.*)$", t) or re.match(r"^(\*{1,4})\s*(.*)$", t)
        if m and (m.group(1) not in notes):
            cur = m.group(1)
            notes[cur] = m.group(2)
        elif cur is not None:
            notes[cur] += ("" if notes[cur].endswith("-") else " ") + t
        else:
            cur = "_"
            notes[cur] = t
    pages.append({"page": pno + 1, "body": merged, "notes": notes})
json.dump(pages, open(out, "w"), ensure_ascii=False, indent=0)
print(len(pages), "pages;", sum(len(p["body"]) for p in pages), "body lines;",
      sum(len(p["notes"]) for p in pages), "notes")
