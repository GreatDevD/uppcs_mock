"""Build Constitution note pages from pages.json (see coi_extract.py).

Usage: python3 -I coi_build.py <pages.json> <contents.json> <out_dir>
Writes Markdown pages into <out_dir>/<NN Topic>/<NN Page>.md and prints a check report.
"""
import json
import os
import re
import sys
from collections import OrderedDict

pages = json.load(open(sys.argv[1]))
contents = json.load(open(sys.argv[2]))
OUT = sys.argv[3]

PART_TITLES = OrderedDict([
    ("I", "The Union and its Territory"), ("II", "Citizenship"), ("III", "Fundamental Rights"),
    ("IV", "Directive Principles of State Policy"), ("IVA", "Fundamental Duties"), ("V", "The Union"),
    ("VI", "The States"), ("VII", "The States in Part B of the First Schedule"),
    ("VIII", "The Union Territories"), ("IX", "The Panchayats"), ("IXA", "The Municipalities"),
    ("IXB", "The Co-operative Societies"), ("X", "The Scheduled and Tribal Areas"),
    ("XI", "Relations between the Union and the States"), ("XII", "Finance Property Contracts and Suits"),
    ("XIII", "Trade Commerce and Intercourse within the Territory of India"),
    ("XIV", "Services under the Union and the States"), ("XIVA", "Tribunals"), ("XV", "Elections"),
    ("XVI", "Special Provisions relating to certain Classes"), ("XVII", "Official Language"),
    ("XVIII", "Emergency Provisions"), ("XIX", "Miscellaneous"), ("XX", "Amendment of the Constitution"),
    ("XXI", "Temporary Transitional and Special Provisions"),
    ("XXII", "Short Title Commencement Authoritative Text in Hindi and Repeals"),
])
PART_DISPLAY = {"XII": "Finance, Property, Contracts and Suits",
                "XIII": "Trade, Commerce and Intercourse within the Territory of India",
                "XXI": "Temporary, Transitional and Special Provisions",
                "XXII": "Short Title, Commencement, Authoritative Text in Hindi and Repeals"}
SCHED = ["FIRST", "SECOND", "THIRD", "FOURTH", "FIFTH", "SIXTH", "SEVENTH", "EIGHTH", "NINTH",
         "TENTH", "ELEVENTH", "TWELFTH"]
SCHED_TITLES = {
    "FIRST": "The States and the Union territories", "SECOND": "Emoluments and allowances of constitutional office-holders",
    "THIRD": "Forms of oaths or affirmations", "FOURTH": "Allocation of seats in the Council of States",
    "FIFTH": "Administration and control of Scheduled Areas and Scheduled Tribes",
    "SIXTH": "Administration of Tribal Areas in Assam Meghalaya Tripura and Mizoram",
    "SEVENTH": "Union List State List and Concurrent List", "EIGHTH": "Languages",
    "NINTH": "Validation of certain Acts and Regulations", "TENTH": "Disqualification on ground of defection",
    "ELEVENTH": "Powers of Panchayats", "TWELFTH": "Powers of Municipalities"}

art_part = {}
expected = []
for p, a in contents["arts"]:
    expected.append(a)
    art_part[a] = p
art_part["238"] = "VII"

SUP = str.maketrans("0123456789*", "⁰¹²³⁴⁵⁶⁷⁸⁹*")


def sup(k):
    return k.translate(SUP)


# ---------- flatten lines ----------
lines = []
for pg in pages:
    for r in pg["body"]:
        r = dict(r)
        r["page"] = pg["page"]
        lines.append(r)
notes_by_page = {pg["page"]: pg["notes"] for pg in pages}

SCHED_RE = re.compile(r"^(?:\{\{fn:[^}]+\}\})?\[?(FIRST|SECOND|THIRD|FOURTH|FIFTH|SIXTH|SEVENTH|EIGHTH|NINTH|TENTH|ELEVENTH|TWELFTH) SCHEDULE\]?\s*$")
PART_HEAD_RE = re.compile(r"^(?:\{\{fn:[^}]+\}\})?\[?PART [IVXL]+[A-Z]?\]?\s*$")
CLAUSE_RE = re.compile(r"^(?:\{\{fn:[^}]+\}\})?\[?\s*(\(([a-z]{1,4}|[ivx]+|\d+[A-Z]?)\)|Provided|Explanation|\d{1,3}[A-Z]{0,3}\.\s)")

# ---------- group into paragraphs, with page tags ----------
paras = []  # dicts: text, page, kind ('p','h','sched','row')
prev = None
mode = "parts"
HDR = re.compile(r"^(\d+\s+THE CONSTITUTION OF INDIA|THE CONSTITUTION OF INDIA\s+\d+|\(Part [IVXL]+[A-Z]?\.?\s*[—⎯-].*\)|\((First|Second|Third|Fourth|Fifth|Sixth|Seventh|Eighth|Ninth|Tenth|Eleventh|Twelfth) Schedule\))$")
for r in lines:
    t = r["text"].rstrip()
    if HDR.match(t.strip()) and r["y"] < 70:
        continue
    if r["page"] == 294 and t.startswith("[Articles 59(3)"):
        paras.append({"text": "SECOND SCHEDULE", "page": 294, "kind": "sched"})
        mode = "sched"
        prev = None
    m = SCHED_RE.match(t.strip())
    if m:
        paras.append({"text": m.group(1) + " SCHEDULE", "page": r["page"], "kind": "sched"})
        mk = re.match(r"^(\{\{fn:[^}]+\}\})", t.strip())
        if mk:
            paras.append({"text": mk.group(1) + "[" + m.group(1) + " SCHEDULE]", "page": r["page"], "kind": "h", "pages": {r["page"]}})
        mode = "sched"
        prev = None
        continue
    if mode == "parts" and PART_HEAD_RE.match(t.strip()):
        if "{{fn:" in t:
            paras.append({"text": t.strip().rstrip("]") , "page": r["page"], "kind": "h", "pages": {r["page"]}})
        prev = None
        continue
    centered = (r["x0"] > 85 and r["x1"] < 300 and not CLAUSE_RE.match(t.strip())) or bool(
        mode == "parts" and re.match(r"^(\{\{fn:[^}]+\}\})?\[?CHAPTER [IVX]+", t.strip()))
    table = ("    " in t.strip()) or ("……" in t) or ("..." in t and mode == "sched")
    new = (prev is None or centered or table or prev.get("centered") or prev.get("table")
           or r["x0"] > prev["x0"] + 4 or prev["x1"] < 300
           or (r["page"] != prev["page"] and r["x0"] > 40)
           or CLAUSE_RE.match(t.strip()) and r["x0"] > 40)
    kind = "h" if centered else ("row" if table else "p")
    if (kind == "h" and paras and paras[-1]["kind"] == "h" and prev is not None and prev.get("centered")
            and (paras[-1]["text"].rstrip().endswith((",", "—", "AND", "THE")) or
                 (paras[-1]["text"].lstrip("[").startswith("CHAPTER") and t.strip().isupper()))):
        paras[-1]["text"] += " " + t.strip()
        prev = dict(r, centered=centered, table=table)
        continue
    if new or not paras:
        paras.append({"text": t.strip(), "page": r["page"], "kind": kind, "pages": {r["page"]}})
    else:
        p = paras[-1]
        if p["text"].endswith("-") and re.search(r"[A-Za-z]-$", p["text"]):
            p["text"] += t.strip()
        else:
            p["text"] += " " + t.strip()
        p.setdefault("pages", set()).add(r["page"])
    prev = dict(r, centered=centered, table=table)

# ---------- footnote handling ----------
FN = re.compile(r"\{\{fn:([^}]+)\}\}")


ALL_NOTES = []


class Notes:
    def __init__(self):
        self.ids = OrderedDict()

    def mark(self, text, page):
        def rep(m):
            key = (page, m.group(1))
            if key not in self.ids:
                self.ids[key] = len(self.ids) + 1
            return sup(str(self.ids[key]))
        return FN.sub(rep, text)

    def render(self, where=None):
        out = []
        for (page, k), n in self.ids.items():
            txt = notes_by_page.get(page, {}).get(k)
            if txt:
                out.append(f"- {sup(str(n))} {txt}")
                ALL_NOTES.append((where, txt))
        self.ids = OrderedDict()
        return out


def md_escape(t):
    t = re.sub(r"^(\d+)\.(\s)", r"\1\\.\2", t)
    t = re.sub(r"^([*+#>-])", r"\\\1", t)
    t = t.replace("<", "&lt;")
    return t


def mark_para(p, notes):
    # markers may sit on any page the paragraph spans: try each page, first page first
    text = p["text"]
    pgs = sorted(p.get("pages", {p["page"]}))

    def rep(m):
        k = m.group(1)
        for pg in pgs:
            if k in notes_by_page.get(pg, {}):
                key = (pg, k)
                if key not in notes.ids:
                    notes.ids[key] = len(notes.ids) + 1
                return sup(str(notes.ids[key]))
        return sup(k)
    return FN.sub(rep, text)


# ---------- footnotes without a marker ----------
ref = {}
for p in paras:
    pgs = sorted(p.get("pages", {p["page"]}))
    for k in FN.findall(p["text"]):
        for pg in pgs:
            if k in notes_by_page.get(pg, {}):
                ref.setdefault(pg, set()).add(k)
                break
UNMARKED = {}
prev_pg = None
last_ref = None
for pg in sorted(notes_by_page):
    keys = list(notes_by_page[pg])
    cont_prev = False
    for i, k in enumerate(keys):
        if k in ref.get(pg, set()):
            cont_prev = False
            continue
        txt = notes_by_page[pg][k]
        if (i == 0 or cont_prev) and last_ref and (k == "_" or not re.match(r"^(Ins|Subs|Omitted|Added|Rep|The|Now|See|Art|Cl|Sub|Para|Entry|Original|In|Re|Words)", txt)):
            lp, lk = last_ref
            notes_by_page[lp][lk] += " " + (txt if k == "_" else k + " " + txt)
            cont_prev = True
        else:
            cont_prev = False
            UNMARKED.setdefault(pg, []).append((k if k != "_" else "") + (" " if k != "_" else "") + txt)
        del notes_by_page[pg][k]
    if notes_by_page[pg]:
        last_ref = (pg, list(notes_by_page[pg])[-1])
    prev_pg = pg

# ---------- split parts into articles ----------
ART_RE = re.compile(r"^((?:\{\{fn:[^}]+\}\})*\*?\[?)\s*(\d{1,3}[A-Z]{0,3})\.\s+(.*)$")
idx = 0
units = []  # ("preamble"|"article"|"sched", key, part, chapter, [paras])
cur = {"type": "preamble", "key": "Preamble", "part": None, "chapter": None, "paras": []}
chapter = None
sched_started = False
exp_pos = 0
last_part = None
chapter_new = False
for p in paras:
    t = p["text"]
    if p["kind"] == "sched":
        units.append(cur)
        cur = {"type": "sched", "key": t.split()[0], "part": None, "chapter": None, "paras": []}
        sched_started = True
        continue
    if not sched_started:
        m = ART_RE.match(t)
        if m and p["kind"] != "h":
            num = m.group(2)
            if num in expected[exp_pos:exp_pos + 6]:
                exp_pos = expected.index(num, exp_pos) + 1
                carry = []
                while cur["paras"] and cur["paras"][-1]["kind"] == "h":
                    carry.insert(0, cur["paras"].pop())
                units.append(cur)
                if art_part.get(num) != last_part and not chapter_new:
                    chapter = None
                last_part = art_part.get(num)
                chapter_new = False
                cur = {"type": "article", "key": num, "part": art_part.get(num), "chapter": chapter, "paras": carry}
        if p["kind"] == "h":
            clean = FN.sub("", t).strip("[] ")
            if re.match(r"^CHAPTER", clean):
                chapter = clean
                chapter_new = True
                cur.setdefault("chapter_starts_after", True)
            if cur["type"] == "preamble" and clean.upper() in ("THE CONSTITUTION OF INDIA", "PREAMBLE"):
                continue
            if re.fullmatch(r"PART [A-Z]{1,2}|\[?THE UNION TERRITORIES\]?|THE STATES IN PART B OF THE FIRST SCHEDULE", clean) and "{{fn:" not in t:
                continue
            if clean.upper() == PART_TITLES.get(cur["part"] or "", "").upper():
                continue
    cur["paras"].append(p)
units.append(cur)

owner = {}
for u in units:
    for p in u["paras"]:
        for pg in p.get("pages", {p["page"]}):
            owner[pg] = u
for pg, lst in UNMARKED.items():
    u = owner.get(pg)
    if u is not None:
        u.setdefault("extra", []).extend(lst)
found = [u["key"] for u in units if u["type"] == "article"]
missing = [a for a in expected if a not in found]
print("articles found", len(found), "expected", len(expected), "missing", missing[:40])

# Part-level headings (Part titles and chapter titles) are emitted by the writer; drop them from article bodies
for u in units:
    if u["type"] != "article":
        continue
    keep = []
    for p in u["paras"]:
        c = FN.sub("", p["text"]).strip("[] ").upper()
        if p["kind"] == "h" and (c.startswith("CHAPTER") or c in {v.upper() for v in PART_TITLES.values()}
                                 or c.startswith("RELATIONS BETWEEN") or c in ("STATES", "PROVISIONS")):
            continue
        keep.append(p)
    u["paras"] = keep


def render_unit(u, notes, heading=True):
    out = []
    first = True
    for p in u["paras"]:
        t = mark_para(p, notes)
        if u["type"] == "article" and first and heading and p["kind"] == "h":
            out.append(f"#### {md_escape(t)}")
            continue
        if u["type"] == "article" and first and heading:
            m = re.match(r"^(\S*?)\s*(\d{1,3}[A-Z]{0,3})\.\s+(.*?)\.?\s*[—⎯]\s*(.*)$", t)
            if m and m.group(2) == u["key"]:
                pre, num, title, rest = m.groups()
                out.append(f"### Article {num}. {pre if pre not in ('', '[') else ''}{title.strip()}".rstrip())
                if rest.strip():
                    out.append(md_escape(rest.strip()))
                first = False
                continue
            out.append(f"### Article {u['key']}")
            first = False
        if p["kind"] != "row":
            t = re.sub(r" {2,}", " ", t)
        if p["kind"] == "h":
            out.append(f"#### {md_escape(t)}")
        else:
            out.append(md_escape(t))
    ns = notes.render(u.get("where"))
    for x in u.get("extra", []):
        ns.append("- " + x)
        ALL_NOTES.append((u.get("where"), x))
    if ns:
        out.append("**Notes**")
        out.append("\n".join(ns))
    return out


def roman_order(p):
    return list(PART_TITLES).index(p)


# ---------- write pages ----------
os.makedirs(OUT, exist_ok=True)
written = []


def write(topic, page, title, lines_md, summary):
    d = os.path.join(OUT, topic)
    os.makedirs(d, exist_ok=True)
    body = f"---\ntitle: {title}\n---\n\n{summary}\n\n" + "\n\n".join(lines_md).strip() + "\n"
    open(os.path.join(d, page + ".md"), "w", encoding="utf-8").write(body)
    written.append((topic, page, len(body.split())))


notes = Notes()
pre = [u for u in units if u["type"] == "preamble"][0]
pre_md = []
for p in pre["paras"]:
    c = FN.sub("", p["text"]).strip()
    if c.upper() in ("THE CONSTITUTION OF INDIA", "PREAMBLE"):
        continue
    pre_md.append(md_escape(re.sub(r" {2,}", " ", mark_para(p, notes))))
ns = notes.render("Preamble")
if ns:
    pre_md += ["**Notes**", "\n".join(ns)]
write("01 Preamble", "01 Preamble", "Preamble", pre_md, "The Preamble as it stands today (official text, Legislative Department, as on 1 May 2026).")

arts = [u for u in units if u["type"] == "article"]
for u in arts:
    u["where"] = "Art. " + u["key"]
for u in units:
    if u["type"] == "sched":
        u["where"] = u["key"].title() + " Sch."
by_part = OrderedDict((p, []) for p in PART_TITLES)
for u in arts:
    by_part[u["part"]].append(u)

ti = 2
for part, title in PART_TITLES.items():
    ulist = by_part[part]
    disp = PART_DISPLAY.get(part, title)
    topic = f"{ti:02d} Part {part} {title}"
    ti += 1
    if part == "VII":
        write(topic, "01 Part VII Repealed", "Part VII – The States in Part B of the First Schedule (repealed)",
              ["[The States in Part B of the First Schedule.]", "Omitted by the Constitution (Seventh Amendment) Act, 1956, s. 29 and Sch. (w.e.f. 1-11-1956)."],
              "Part VII (Article 238) was omitted by the Seventh Amendment, 1956; Part B states ceased to exist.")
        continue
    # chunk: new page at chapter change, max 14 articles or 3500 words
    chunks, curc, words = [], [], 0
    for u in ulist:
        w = sum(len(p["text"].split()) for p in u["paras"])
        if curc and (u["chapter"] != curc[-1]["chapter"] or len(curc) >= 16 or words + w > 4500):
            chunks.append(curc)
            curc, words = [], 0
        curc.append(u)
        words += w
    if curc:
        if chunks and len(curc) < 4 and curc[0]["chapter"] == chunks[-1][-1]["chapter"]:
            chunks[-1] += curc
        else:
            chunks.append(curc)
    for i, ch in enumerate(chunks, 1):
        a, b = ch[0]["key"], ch[-1]["key"]
        rng = f"Article {a}" if a == b else f"Articles {a} to {b}"
        md = []
        lastch = None
        for u in ch:
            if u["chapter"] and u["chapter"] != lastch and part in ("V", "VI", "XI", "XII", "XIV", "XV", "XVIII", "XIX", "XXI", "XVII", "III", "IV", "X", "XX", "XIII", "XVI", "IXB"):
                md.append("## " + md_escape(u["chapter"]))
            lastch = u["chapter"]
            md += render_unit(u, notes)
        chap = ch[0]["chapter"]
        cm = re.match(r"CHAPTER ([IVX]+)\.?\s*[—⎯-]\s*(.*)", chap or "")
        small = {"of", "the", "and", "in", "to", "for", "as", "on", "by"}
        cdisp = ""
        if cm:
            words = [w if (i and w.lower() in small) else w.capitalize() for i, w in enumerate(cm.group(2).lower().split())]
            cdisp = f" · Chapter {cm.group(1)} – " + " ".join(words).replace("Auditor-general", "Auditor-General")
        summ = f"Part {part} – {disp}" + cdisp + f" · {rng} (official text as on 1 May 2026)."
        write(topic, f"{i:02d} {rng}", f"Part {part} – {rng}", md, summ)

sched_units = [u for u in units if u["type"] == "sched"]
topic = f"{ti:02d} Schedules"
ti += 1
for u in sched_units:
    n = SCHED.index(u["key"]) + 1
    md = render_unit(u, notes, heading=False)
    st = SCHED_TITLES[u["key"]]
    write(topic, f"{n:02d} {u['key'].title()} Schedule", f"{u['key'].title()} Schedule – {st}", md,
          f"{u['key'].title()} Schedule – {st} (official text as on 1 May 2026).")

json.dump(ALL_NOTES, open(os.path.join(OUT, "..", "all_notes.json"), "w"), ensure_ascii=False)
json.dump({"next_topic": ti}, open(os.path.join(OUT, "..", "coi_meta.json"), "w"))
print(len(written), "pages written;", "largest:", sorted(written, key=lambda x: -x[2])[:4])
