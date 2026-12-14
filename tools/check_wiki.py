"""Quality checks for the wiki. Run from the repository root:  python tools/check_wiki.py

Checks: broken [[wikilinks]], duplicate page names, missing frontmatter, analysis pages
without a Key takeaways box, orphan pages (no incoming links), and legal texts without
a source summary. Exit code 1 if a blocking problem (broken link, duplicate, no frontmatter) is found.
"""
import os, pathlib, re, sys
from collections import Counter

def read(p):
    """Read a file, also when its full path exceeds the Windows 260-character limit."""
    s = str(p.resolve())
    if os.name == 'nt' and not s.startswith('\\\\?\\'):
        s = '\\\\?\\' + s
    with open(s, encoding='utf-8') as f:
        return f.read()

ROOT = pathlib.Path(__file__).resolve().parent.parent
WIKI, LEGAL = ROOT / 'wiki', ROOT / 'legal-texts'
FM_KEYS = ('type', 'title', 'status', 'jurisdiction', 'tags')

pages = {p.stem: p for p in WIKI.rglob('*.md')}
legal = {p.stem: p for p in LEGAL.rglob('*.md') if p.name.lower() != 'readme.md'}
known = {k.lower() for k in pages} | {k.lower() for k in legal}
dups = [n for n, c in Counter(p.stem.lower() for p in WIKI.rglob('*.md')).items() if c > 1]

broken, no_fm, no_kt, incoming = [], [], [], Counter()
for name, p in pages.items():
    t = read(p)
    end = t.find('\n---', 3) if t.startswith('---') else -1
    if end < 0 or not all(re.search(rf'^{k}:', t[:end], re.M) for k in FM_KEYS):
        no_fm.append(name)
    if p.relative_to(WIKI).parts[0] == 'analyses' and '**Key takeaways' not in t:
        no_kt.append(name)
    for target in re.findall(r'\[\[([^\]|#]+)', t):
        k = target.strip().rstrip('\\').split('/')[-1].removesuffix('.md')
        if k.lower() not in known:
            broken.append((name, k))
        elif k != name:
            incoming[k.lower()] += 1

hubs = {'index', 'overview', 'log', 'open-questions'}
orphans = sorted(n for n in pages if n.lower() not in incoming and n not in hubs)
summaries = {n.removesuffix(' - summary').lower() for n in pages if n.endswith(' - summary')}
unsummarised = sorted(n for n in legal if n.lower() not in summaries)

def show(title, items, limit=30):
    print(f'{"OK  " if not items else "!!  "}{title}: {len(items)}')
    for x in items[:limit]: print('      ', x)
    if len(items) > limit: print(f'       ... and {len(items) - limit} more')

print(f'Wiki pages: {len(pages)} | legal texts: {len(legal)}\n')
show('Broken wikilinks', broken)
show('Duplicate page names', dups)
show('Pages without complete frontmatter', no_fm)
show('Analysis pages without Key takeaways', no_kt)
show('Orphan pages (no incoming links)', orphans)
show('Legal texts without a source summary', unsummarised)
sys.exit(1 if (broken or dups or no_fm) else 0)
