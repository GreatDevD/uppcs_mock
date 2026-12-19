"""Build amendment pages from the official footnotes collected by coi_build.py.

Usage: python3 -I coi_amend.py <all_notes.json> <topic_dir>
"""
import json
import os
import re
import sys
from collections import OrderedDict, defaultdict

notes = json.load(open(sys.argv[1]))
OUT = sys.argv[2]

UNITS = {"first": 1, "second": 2, "third": 3, "fourth": 4, "fifth": 5, "sixth": 6, "seventh": 7, "eighth": 8,
         "ninth": 9, "tenth": 10, "eleventh": 11, "twelfth": 12, "thirteenth": 13, "fourteenth": 14,
         "fifteenth": 15, "sixteenth": 16, "seventeenth": 17, "eighteenth": 18, "nineteenth": 19,
         "twentieth": 20, "thirtieth": 30, "fortieth": 40, "fiftieth": 50, "sixtieth": 60, "seventieth": 70,
         "eightieth": 80, "ninetieth": 90, "hundredth": 100}
TENS = {"twenty": 20, "thirty": 30, "forty": 40, "fifty": 50, "sixty": 60, "seventy": 70, "eighty": 80, "ninety": 90}
CARD = {"one": 1, "two": 2, "three": 3, "four": 4, "five": 5, "six": 6, "seven": 7, "eight": 8, "nine": 9,
        "ten": 10, "eleven": 11, "twelve": 12}


def ordinal(words):
    w = words.lower().replace("-", " ").replace(" and ", " ").split()
    n = 0
    if "hundred" in w:
        i = w.index("hundred")
        n = 100 * (CARD.get(w[i - 1], 1) if i > 0 else 1)
        w = w[i + 1:]
        if not w:
            return n
    if len(w) == 1 and w[0] == "hundredth":
        return 100
    if len(w) == 2 and w[0] in TENS:
        return n + TENS[w[0]] + UNITS[w[1]]
    if len(w) == 1:
        return n + UNITS[w[0]]
    raise ValueError(words)


ACT = re.compile(r"Constitution \(([A-Za-z\- ]+?) Amendment\) Act,\s*(\d{4})")
ACTION = [("Ins.", "inserted"), ("Subs.", "substituted"), ("Added", "added"), ("Omitted", "omitted"),
          ("omitted", "omitted"), ("Rep.", "repealed"), ("Re-numbered", "renumbered"), ("Renumbered", "renumbered"),
          ("shall stand", "to be changed (date not notified)"), ("substituted", "substituted"), ("inserted", "inserted"),
          ("added", "added")]

amend = defaultdict(lambda: {"year": None, "items": OrderedDict(), "wef": set()})
last = None
for where, txt in notes:
    found = ACT.findall(txt)
    acts = []
    for words, year in found:
        try:
            acts.append((ordinal(words), int(year)))
        except (ValueError, KeyError, IndexError):
            pass
    if not acts and "ibid" in txt and last:
        acts = [last]
    if not acts:
        continue
    last = acts[-1]
    action = next((v for k, v in ACTION if k in txt), "amended")
    for n, y in acts:
        a = amend[n]
        a["year"] = y
        a["items"].setdefault(where or "Preamble", set()).add(action)
        for d in re.findall(r"w\.r?\.e\.f\.\s*([\d-]+\d)", txt):
            a["wef"].add(d)

os.makedirs(OUT, exist_ok=True)


def row(n):
    a = amend.get(n)
    if not a:
        return f"| **{n}** | – | Not shown in the current footnotes (its changes were later replaced, or it amended an Appendix or a provision since omitted) |"
    items = "; ".join(f"{w} ({', '.join(sorted(v))})" for w, v in a["items"].items())
    return f"| **{n}** | {a['year']} | {items} |"


head = "| Amendment | Year | Provisions it changed (from the official footnotes) |\n|---|---|---|"
max_n = max(amend)
ranges = [(1, 35), (36, 70), (71, max_n)]
for i, (lo, hi) in enumerate(ranges, 1):
    body = [head] + [row(n) for n in range(lo, hi + 1)]
    txt = (f"---\ntitle: Constitutional amendments {lo} to {hi}\n---\n\n"
           f"Every constitutional amendment from the {lo} to the {hi}, with the year and the provisions it changed, "
           f"taken from the footnotes of the official text (as on 1 May 2026).\n\n" + "\n".join(body) + "\n\n"
           "> [!NOTE]\n> This list is built from the footnotes printed under the official text. A footnote shows the amendment "
           "that last changed a provision, so an amendment whose change was later replaced by another amendment may show "
           "fewer provisions (or none). For what each important amendment did, see Notes › Polity & Governance › "
           "Amendment and basic structure › Important constitutional amendments.\n")
    open(os.path.join(OUT, f"{i:02d} Amendments {lo} to {hi}.md"), "w", encoding="utf-8").write(txt)
print("amendments found:", len(amend), "max", max_n, "missing:", [n for n in range(1, max_n + 1) if n not in amend])
