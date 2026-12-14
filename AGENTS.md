# AGENTS.md – schema of the US Chemical Legislation Wiki

Instructions for AI assistants working in this repository. The repository follows Andrej Karpathy's [LLM Wiki](https://gist.github.com/karpathy/442a6bf555914893e9891c11519de94f) pattern: immutable raw sources, an LLM-maintained wiki and this schema file. It is the US sister of the EU Chemical Legislation Wiki and uses the same structure. The full operating guide is [`workflows/01-workflows-and-rules.md`](workflows/01-workflows-and-rules.md); keep this file consistent with it.

## Layers
1. `legal-texts/` – **immutable** Markdown conversions of US federal legal texts (U.S. Code chapters, eCFR parts, Federal Register final rules, public laws), in `core-horizontal/` and `industries/`. Never edit, rename, move or delete. They have no PDF pages: cite by U.S.C. section, CFR section (§) or Federal Register page (`[[Page N]]` markers in FR rules – never copy those markers into wiki pages).
2. `wiki/` – assistant-written pages: `index.md`, `overview.md`, `log.md`, `open-questions.md`, `sources/{Chemical core horizontal law, Chemical industries law}/`, `legislation/{Core horizontal, Industries}/`, `concepts/`, `entities/`, `analyses/{Core horizontal legislation (flat), Industries/<Industry>}/`.
3. `tools/` – `check_wiki.py` (quality checks), `merge_contrib.py` (merges parallel writers' contribution files into the hubs). There is no HTML edition.

## Answering questions
- Read `wiki/index.md` first, then the relevant pages; open the legal text for detail.
- **Never answer from memory.** Cite wiki pages and the section (U.S.C. / CFR / FR page). Say clearly when the wiki does not cover something.
- The wiki is a research aid, not legal advice; point to eCFR, govinfo (U.S. Code) and the Federal Register for the authentic text. State law (California Proposition 65, state PFAS laws …) is not covered.

## Conventions when writing
- Plain page titles; source summaries are `<legal text file name> - summary`. Never use `\ / : * ? " < > |` in names.
- Obsidian wikilinks `[[Page Name]]` only; no folder prefixes; legal texts are linked by file name.
- Frontmatter on every page: type, title, status, jurisdiction (`US`), reference, effective_date, last_verified, sources, tags (`core-horizontal` / `industry` + industry and topic tags).
- Every factual claim cites a page: `(Source: [[... - summary]], 40 CFR 711.8(b))`, `(Source: [[... - summary]], 15 U.S.C. 2604(a))` or `(Source: [[... - summary]], 89 FR 44150)`.
- Analysis pages open with a **Key takeaways** box. Each industry has three pages: start here (major requirements at a glance), alignment with core horizontal legislation (alignment map with codes Builds on / Lex specialis / Excluded / Stricter / Parallel / Trigger, plus an "Environmental and safety claims" section and an FTC Green Guides row), deadlines and action checklist.
- Core horizontal legislation is mandatory federal law (TSCA, OSHA, FIFRA, EPCRA, CERCLA, RCRA, CAA, CWA, SDWA, HMTA/HMR, CPSA/FHSA/PPPA, security and trade controls). There is no voluntary ecolabel layer yet; the FTC Green Guides (guidance) sit in Industries.
- Uncertain, inferred or calculated points – and any suspected later development (amendment, stay, vacatur, rescission, lapsed authority) not visible in the text – go to `open-questions.md`. Contradictions are flagged, never silently overwritten.
- No personal or confidential data. No feedback or contact boxes.
- After any change: append to `wiki/log.md`, update `wiki/index.md`, run `python tools/check_wiki.py`, and raise the version of the workflows and rules file.

## Workflows
Ingest, query, lint, parallel agents and versioning: [`workflows/01-workflows-and-rules.md`](workflows/01-workflows-and-rules.md). Writer brief: [`workflows/02-writer-brief-template.md`](workflows/02-writer-brief-template.md). Ready-made prompts: [`workflows/03-prompt-library.md`](workflows/03-prompt-library.md).
