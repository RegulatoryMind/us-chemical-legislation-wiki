"""Merge the contribution files of parallel writers (contrib/<ID>.md) into the wiki hubs.
Run from the repository root:

    python tools/merge_contrib.py --ingest 1 --date 2026-12-13            # first build: (re)writes the hubs
    python tools/merge_contrib.py --ingest 2 --date 2027-01-20 --append   # later ingest: appends to the hubs

What it writes:
  wiki/index.md                         catalogue of every page, by folder (descriptions from "## Index lines",
                                        otherwise from the page's first paragraph)
  wiki/open-questions.md                numbered open questions, grouped by writer area (append mode continues numbering)
  wiki/concepts/Acronyms and glossary.md  merged acronym table (existing rows kept, new acronyms added)
  between <!-- timeline:start --> and <!-- timeline:end --> in wiki/overview.md: the combined timeline

Area names per writer ID come from contrib/areas.json ({"W01": "TSCA - framework and reporting", ...}).
"""
import argparse, json, os, pathlib, re
from collections import OrderedDict

def read(p):
    """Read a file, also when its full path exceeds the Windows 260-character limit."""
    s = str(p.resolve())
    if os.name == 'nt' and not s.startswith('\\\\?\\'):
        s = '\\\\?\\' + s
    with open(s, encoding='utf-8') as f:
        return f.read()

ROOT = pathlib.Path(__file__).resolve().parent.parent
WIKI, CONTRIB = ROOT / "wiki", ROOT / "contrib"

ap = argparse.ArgumentParser()
ap.add_argument("--ingest", required=True)
ap.add_argument("--date", required=True)
ap.add_argument("--append", action="store_true")
args = ap.parse_args()

areas = json.loads((CONTRIB / "areas.json").read_text(encoding="utf-8")) if (CONTRIB / "areas.json").exists() else {}
files = sorted(p for p in CONTRIB.glob("*.md") if re.match(r"^[A-Z]+\d+$", p.stem))

def section(text, title):
    m = re.search(rf"^## {re.escape(title)}\s*$(.*?)(?=^## |\Z)", text, re.M | re.S)
    return m.group(1).strip() if m else ""

def table_rows(block):
    rows = []
    for line in block.splitlines():
        line = line.strip()
        if not line.startswith("|") or re.match(r"^\|[\s:|-]+\|$", line):
            continue
        cells = [c.strip() for c in line.strip("|").split("|")]
        rows.append(cells)
    if rows and rows[0] and rows[0][0].lower().startswith(("acronym", "date")):
        rows = rows[1:]
    return rows

# ---------- collect ----------
index_desc, oq, acr, timeline = {}, OrderedDict(), OrderedDict(), []
for f in files:
    t = read(f)
    for m in re.finditer(r"^\s*-\s*\[\[([^\]|]+)(?:\|[^\]]*)?\]\]\s*[-–—:]\s*(.+)$", section(t, "Index lines"), re.M):
        index_desc.setdefault(m.group(1).strip(), m.group(2).strip())
    items = re.findall(r"^\s*\d+\.\s+(.+?)(?=^\s*\d+\.\s|\Z)", section(t, "Open questions"), re.M | re.S)
    if items:
        oq[f.stem] = [" ".join(i.split()) for i in items]
    for r in table_rows(section(t, "Acronyms")):
        if len(r) >= 2 and r[0]:
            key = r[0]
            if key not in acr:
                acr[key] = [r[1], r[2] if len(r) > 2 else ""]
            elif r[1].lower() not in acr[key][0].lower():
                acr[key][0] += f"; {r[1]}"
    for r in table_rows(section(t, "Timeline events")):
        if len(r) >= 4 and re.match(r"^\d{4}", r[0]):
            timeline.append(r[:4])

# ---------- index ----------
ORDER = ["analyses/Core horizontal legislation", "analyses/Industries", "legislation/Core horizontal", "legislation/Industries",
         "concepts", "entities", "sources/Chemical core horizontal law", "sources/Chemical industries law"]
CORE_PIN = ["Core horizontal legislation - start here", "Core horizontal legislation - overview of decision-making bodies and timeline",
            "Core horizontal legislation - how the core laws fit together", "Core horizontal legislation - deadlines and action checklist"]
IND_PIN = [" - start here", " - alignment with core horizontal legislation", " - deadlines and action checklist"]

def first_para(p):
    t = read(p)
    t = re.sub(r"^---.*?\n---\s*", "", t, flags=re.S)
    for para in re.split(r"\n\s*\n", t):
        s = para.strip()
        if s and not s.startswith(("#", ">", "|", "-", "*", "```", "<!--")):
            s = re.sub(r"\(Source:[^)]*\)", "", s)
            s = re.sub(r"\[\[([^\]|]+)\|([^\]]+)\]\]", r"\2", s)
            s = re.sub(r"\[\[([^\]]+)\]\]", r"\1", s)
            s = " ".join(s.split())
            return (s[:180] + "…") if len(s) > 180 else s
    return ""

def line(p):
    return f"- [[{p.stem}]] - {index_desc.get(p.stem) or first_para(p)}"

pages = [p for p in WIKI.rglob("*.md") if p.parent != WIKI]
total = len(list(WIKI.rglob("*.md")))
out = ["---", "type: hub", "title: index", "status: n/a", "jurisdiction: US", "reference: n/a", "effective_date: n/a",
       f"last_verified: {args.date}", "sources: n/a", "tags: [hub]", "---", "", "# index", "",
       f"Catalogue of every page of the US Chemical Legislation Wiki ({total} pages, generated {args.date}). "
       "Start with [[Core horizontal legislation - start here]] or [[Industries - start here]]; "
       "the synthesis is in [[overview]], the history in [[log]] and the known gaps in [[open-questions]].", ""]
for folder in ORDER:
    base = WIKI / folder
    if not base.exists():
        continue
    out.append(f"## {folder}\n")
    if folder == "analyses/Industries":
        top = sorted(base.glob("*.md"), key=lambda p: (0 if p.stem.endswith("start here") else 1, p.stem))
        out += [line(p) for p in top]
        for d in sorted(x for x in base.iterdir() if x.is_dir()):
            out.append(f"\n### {d.name}\n")
            ps = sorted(d.glob("*.md"), key=lambda p: next((i for i, s in enumerate(IND_PIN) if p.stem.endswith(s)), 9))
            out += [line(p) for p in ps]
    else:
        ps = sorted(base.glob("*.md"), key=lambda p: (CORE_PIN.index(p.stem) if p.stem in CORE_PIN else 99, p.stem.lower()))
        out += [line(p) for p in ps]
    out.append("")
(WIKI / "index.md").write_text("\n".join(out) + "\n", encoding="utf-8")

# ---------- open questions ----------
oqp = WIKI / "open-questions.md"
start = 1
if args.append and oqp.exists():
    nums = [int(n) for n in re.findall(r"^(\d+)\.", read(oqp), re.M)]
    start = max(nums, default=0) + 1
    body = [read(oqp).rstrip(), ""]
else:
    body = ["---", "type: hub", "title: open-questions", "status: n/a", "jurisdiction: US", "reference: n/a", "effective_date: n/a",
            f"last_verified: {args.date}", "sources: n/a", "tags: [hub]", "---", "", "# open-questions", "",
            "Numbered register of contradictions, gaps, partial or truncated legal texts, garbled tables, dates to verify and "
            "suspected later developments (amendments, stays, vacaturs, rescissions) that the legal texts in this wiki do not show. "
            "Numbers are permanent: resolved items are marked **Resolved (date)**, never renumbered. See [[index]] and [[log]].", ""]
body.append(f"## Ingest #{args.ingest} ({args.date})\n")
n = start
for wid, items in oq.items():
    body.append(f"### {areas.get(wid, wid)}\n")
    for it in items:
        body.append(f"{n}. {it}")
        n += 1
    body.append("")
oqp.write_text("\n".join(body) + "\n", encoding="utf-8")

# ---------- acronyms ----------
gp = WIKI / "concepts" / "Acronyms and glossary.md"
existing = {}
head = None
if gp.exists():
    gt = read(gp)
    for r in table_rows(gt):
        if len(r) >= 2:
            existing[r[0]] = r[1:]
    head = gt.split("\n| Acronym", 1)[0].rstrip()
for k, v in acr.items():
    existing.setdefault(k, v)
if head is None:
    head = "\n".join(["---", "type: concept", "title: Acronyms and glossary", "status: n/a", "jurisdiction: US", "reference: n/a",
                      "effective_date: n/a", f"last_verified: {args.date}", "sources: n/a", "tags: [glossary]", "---", "",
                      "# Acronyms and glossary", "",
                      "Every acronym used in the wiki, with its meaning and the main page that explains it. See also [[index]].", ""])
rows = ["| Acronym | Meaning | Main page |", "|---|---|---|"] + [f"| {k} | {v[0]} | {v[1] if len(v) > 1 else ''} |"
                                                                for k, v in sorted(existing.items(), key=lambda kv: kv[0].lower())]
gp.write_text(head + "\n\n" + "\n".join(rows) + "\n", encoding="utf-8")

# ---------- timeline ----------
ov = WIKI / "overview.md"
tl = ["| Date | Event | Act | Source page |", "|---|---|---|---|"]
seen = set()
for r in sorted(timeline, key=lambda r: r[0]):
    key = (r[0], r[1].lower()[:60])
    if key in seen:
        continue
    seen.add(key)
    tl.append("| " + " | ".join(r) + " |")
(CONTRIB / "_timeline.md").write_text("\n".join(tl) + "\n", encoding="utf-8")
if ov.exists():
    ot = read(ov)
    if "<!-- timeline:start -->" in ot:
        ot = re.sub(r"<!-- timeline:start -->.*?<!-- timeline:end -->",
                    "<!-- timeline:start -->\n" + "\n".join(tl) + "\n<!-- timeline:end -->", ot, flags=re.S)
        ov.write_text(ot, encoding="utf-8")

print(f"index: {total} pages | open questions: {start}-{n - 1} | acronyms: {len(existing)} | timeline rows: {len(tl) - 2}")
