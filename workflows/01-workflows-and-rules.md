---
title: US Chemical Legislation Wiki - workflows and rules
version: 1.0
last_updated: 2026-12-13
---

# US Chemical Legislation Wiki – Workflows and Rules

> The operating guide for building and maintaining this wiki with an AI assistant. Give this file (or [AGENTS.md](../AGENTS.md), its short version) to your assistant before any change. It works with any assistant that can read and write files (Claude Code, GitHub Copilot, Cursor, Codex …). It mirrors the rules of the EU Chemical Legislation Wiki, adapted to US federal law. The maintainer's versioned master copy of these rules is kept outside the repository; keep the two consistent.

**Roles** – **Maintainer**: the human expert who chooses sources, asks questions and takes decisions. **Assistant**: the AI that writes and maintains the wiki pages.

## 1. Purpose
A compounding knowledge base on **US federal chemical legislation** for chemical formulators, suppliers and regulatory experts. Two layers:
- **Core horizontal legislation** – federal laws that apply to chemicals whatever the sector: TSCA (statute, Lautenberg Act, 40 CFR 700–799 incl. section 6 risk-management and PBT rules and PFAS reporting), OSH Act and OSHA standards (HazCom 1910.1200 and the 2024 update, Subpart Z, PSM, HAZWOPER, laboratory, flammable liquids, silica), FIFRA (statute and 40 CFR 152–174), EPCRA (355, 370, 372), CERCLA (302, NCP 300, PFOA/PFOS designation), Pollution Prevention Act, RCRA (260–279), Clean Air Act (61, 68 RMP, 82 ozone, 84 HFC), Clean Water Act (112, 116, 117, 122, 129, 131, 401, 403), SDWA (141–143, PFAS NPDWR, LCRI), HMTA and the Hazardous Materials Regulations (49 CFR 171–180), CPSA, FHSA and PPPA (16 CFR 1107, 1112, 1303, 1500, 1700), and security and trade controls (CFATS, CWC Act, Controlled Substances Act and DEA listed chemicals, federal explosives law and ATF, Mercury Export Ban Act). There is **no voluntary ecolabel layer** yet (EPA Safer Choice is not in the legal texts).
- **Industry (sector) legislation** – 15 industries whose sector laws build on, replace, exclude or tighten the core laws.

Built from official US texts (U.S. Code chapters from govinfo, eCFR parts, Federal Register final rules, public laws) converted from HTML to Markdown, using Andrej Karpathy's **[LLM Wiki pattern](https://gist.github.com/karpathy/442a6bf555914893e9891c11519de94f)**. **Research aid, not legal advice.** State law (e.g. California Proposition 65, state PFAS laws) is out of scope.

## 2. Repository layout
| What | Location |
|---|---|
| Legal texts in Markdown (immutable) | `legal-texts/core-horizontal/` and `legal-texts/industries/` |
| Wiki pages (assistant-owned) | `wiki/` |
| Short schema for AI assistants | `AGENTS.md` (+ `CLAUDE.md` pointer) |
| Workflows, writer brief, prompts | `workflows/` |
| Tools | `tools/check_wiki.py`, `tools/merge_contrib.py` |
| Working files of parallel ingests | `contrib/` (brief, page registry, assignments, contribution files; not published) |
| Original HTML downloads | outside the repository (the Markdown files keep the source URL) |

There is **no HTML edition** of this wiki. The repository root is an Obsidian vault.

## 3. The three layers
1. **`legal-texts/`** – immutable. Never edit, rename, move or delete a text (except to fix a conversion error, which is logged). New texts are added as new files.
2. **`wiki/`** – written by the assistant; the maintainer reads, asks and decides.
3. **`AGENTS.md` + `workflows/`** – schema and rules; every structural decision is recorded here.

## 4. Wiki structure
```
wiki/
├── index.md · overview.md (synthesis + combined timeline) · log.md (append-only) · open-questions.md (numbered)
├── sources/
│   ├── Chemical core horizontal law/   one "<legal text file name> - summary.md" per text
│   └── Chemical industries law/
├── legislation/
│   ├── Core horizontal/                one page per core act or group of related CFR parts
│   └── Industries/                     one page per sector act or group of related CFR parts
├── concepts/           cross-cutting topics + "Acronyms and glossary"
├── entities/           agencies, boards and committees
└── analyses/
    ├── Core horizontal legislation/    flat, in this order:
    │     start here · overview of decision-making bodies and timeline · how the core laws fit together ·
    │     deadlines and action checklist · topic analyses A–Z (Air and water; Chemical accident prevention;
    │     Consumer product safety; FIFRA antimicrobials; Hazardous materials transport; Hazardous waste;
    │     HazCom 2024; PFAS across US federal law; Release reporting; Security and trade controls;
    │     TSCA quick guide; TSCA section 6; Worker protection)
    └── Industries/                     Industries - start here · alignment matrix with core horizontal legislation
        └── <Industry>/                 three pages per industry
```
**Industries (15):** Batteries and mercury-containing products · Chemical manufacturing · Cosmetics and personal care · Detergents and cleaning products · Drinking water and water treatment · Food contact materials · Food safety, additives and residues · Medical devices · Medicinal products · Packaging and consumer labelling · Paints, coatings and solvents · Pesticides and agrochemicals · Pulp, paper and board · Textiles and apparel · Toys and children's products.

**Each industry folder has three pages:**
1. **`<Industry> - start here`** – industry in one paragraph; **Major requirements at a glance** (Requirement | Legal basis (act + section) | Who must comply | When | Core law it relies on; 8–15 rows); reading order; question-to-page table; detailed pages; agencies; environmental and safety claims.
2. **`<Industry> - alignment with core horizontal legislation`** – **Alignment map** (Core law | Relationship | How the sector law uses or interprets it | Sector-law section | Practical consequence) with rows at least for TSCA, OSHA HazCom, FIFRA, EPCRA/CERCLA, RCRA, CAA/CWA where relevant, DOT HMR, CPSA/FHSA/PPPA, plus a row "FTC Green Guides (environmental claims)"; **Interpretation insights** (5–10); **Environmental and safety claims**; gaps and frictions; what to check when a core law changes.
3. **`<Industry> - deadlines and action checklist`** – timeline (Date | What happens | Legal basis | Source) and a `- [ ]` checklist grouped *Now / Next 12 months / Later*.

**Relationship codes:** Builds on (cross-references the core law) · Lex specialis (a sector rule replaces the core rule) · Excluded (the product is outside the core law, e.g. TSCA's "chemical substance" excludes pesticides, foods, food additives, drugs, cosmetics and devices) · Stricter · Parallel · Trigger (a core classification or listing triggers a sector consequence).

**Adding a new industry:** a new folder with the three pages, a row in *Industries - start here* and in the alignment matrix. **Adding a major core law:** its own topic analysis in the core group, with an industry table kept in line with the industry alignment pages.

## 5. Page rules
- **File names:** plain titles; source summaries are exactly `<legal text file name> - summary.md`; never `\ / : * ? " < > |`. Legislation pages: short name + citation, e.g. `TSCA Chemical Data Reporting (40 CFR Part 711)`.
- **Links:** Obsidian wikilinks `[[Page Name]]` / `[[Page Name|text]]` only; no folder prefixes, no `.md`. Source summaries link their legal text `[[<file name>]]`. **Never copy the `[[Page N]]` markers of Federal Register texts or the `**Original HTML:**` link into wiki pages.**
- **Frontmatter:** `type` (source | legislation | concept | entity | analysis | hub), `title`, `status` (in force | amended | repealed | proposed | final rule (published) | guidance | n/a), `jurisdiction: US`, `reference` (e.g. `15 U.S.C. 2601 et seq.` · `40 CFR Part 711; 76 FR 54933, 6 Sept 2011` · `89 FR 44144, 20 May 2024`), `effective_date`, `last_verified`, `sources`, `tags` (`core-horizontal` | `industry`, industry tag, topic tags such as `tsca`, `osha`, `hazcom`, `fifra`, `epcra`, `cercla`, `rcra`, `caa`, `cwa`, `sdwa`, `hmr`, `cpsc`, `fda`, `ftc`, `security`, `pfas`, `waste`, `worker-protection`, `labelling`, `voc`).
- **Legislation pages:** group note `> **Group:** Core horizontal legislation | Industry: <industry>. **New to this area?** Start at [[...]]. Acronyms: [[Acronyms and glossary]]`; sections: in one paragraph; scope and exclusions; key obligations (table with section and date); definitions; dates and deadlines; amendments and what supersedes what; how it links to core law / how sector laws build on it; relevance for formulators and suppliers; related acts.
- **Analysis pages:** directly under the H1 a **Key takeaways** blockquote: one italic "What this page is for" line, then 3–5 bold-labelled bullets (Status · Impact on products, labels or dossiers · Deadlines · Link to core law · Open risk); grounded in the page, no citations in the box; refresh on every change.
- **Citations:** every factual claim: `(Source: [[<text> - summary]], 40 CFR 711.8(b))`, `15 U.S.C. 2604(a) (TSCA sec. 5(a))`, `89 FR 44150` or `Pub. L. 114-182, sec. 6`. Source summaries cite the legal text the same way.
- **Versions of the texts:** eCFR parts are the *current* text at download (no "as of" date in the file – record the download month); U.S. Code chapters are the 2024 edition; Federal Register rules are the text as published (later corrections, stays, vacaturs or rescissions are not shown). Record the kind in every summary.
- **Accuracy:** exact section numbers, values and dates; **never rely on the assistant's memory**. Uncertain, inferred or calculated points – and suspected later developments – go to `open-questions.md` as "verify on eCFR / Federal Register".
- **Contradictions:** flag, never silently overwrite; mark old claims "superseded by … (date)".
- **One page per topic;** for overlaps add `> **Main page for this topic:** [[...]]`.
- **Keep the navigation pages current on every ingest** (start pages, decision-making overview, alignment matrix, deadline checklists, timelines incl. the combined timeline in `overview.md`).
- **Language:** English; official titles and citations. **Privacy:** no personal data, no internal company information, no feedback or contact boxes.
- **Renaming breaks wikilinks:** change `title` and H1 instead, unless all links are rewritten in the same pass.

## 6. Adding legal texts
1. Download the official text: U.S. Code chapter (govinfo, latest edition), eCFR part (ecfr.gov/current), Federal Register rule (govinfo or federalregister.gov), public law (govinfo).
2. Convert HTML to Markdown keeping headings (`##### §` sections), tables and, for FR rules, the `[[Page N]]` page markers. Put `# <file name>`, `**Source URL:**` and `**Source title:**` at the top.
3. Name the file `<citation> - <agency or act> - <short title>.md` (e.g. `40 CFR Part 711 - TSCA - Chemical Data Reporting (CDR).md`) and save it in `legal-texts/core-horizontal/` or `legal-texts/industries/`.
4. Spot-check headings, section numbers, a few tables and the end of the file.

## 7. Ingest workflow
*Trigger: the maintainer adds texts and says "Ingest".*
1. **Find new texts:** a text is new when `wiki/sources/<folder>/` has no `<file name> - summary.md` (`python tools/check_wiki.py` lists them).
2. **Check each text:** what it really contains (whole part? one subpart? truncated?), kind and version, duplicates, garbled tables. Record findings in the summary and `open-questions.md`.
3. **Read the hubs** (`index`, `overview`, `open-questions`).
4. **Write source summaries** (identity; structure with section ranges; key content; key dates; relevance; links core ↔ industry; transcription notes; related pages). Large texts: list headings with search, then read the sections that matter.
5. **Create or update knowledge pages**; add each new act to its group and each sector act to its industry's three pages and the alignment matrix.
6. **Update the hubs:** `index.md`, `overview.md` (synthesis + combined timeline), `log.md` (`## [YYYY-MM-DD] ingest | <title>`), `open-questions.md` (new numbered items), *Acronyms and glossary*.
7. **Keep changes focused** (about 25 existing pages at most per ingest).
8. **Lint:** `python tools/check_wiki.py` – 0 broken links, 0 duplicates, frontmatter complete, Key takeaways on every analysis page, no orphans.
9. **Update the rules** (this file, `AGENTS.md` if structure changed, the maintainer's versioned master copy) and **report**: texts ingested, pages created/updated, new open questions, check results, new rules version.

## 8. Large ingests with parallel AI agents
For more than ~15 new texts:
1. Write a **page registry** (`contrib/REGISTRY.md`: every page and the writer that owns it) and one assignment file per writer (`contrib/assign/<ID>.txt`).
2. Give every writer the same **[writer brief](02-writer-brief-template.md)** (`contrib/BRIEF.md`). Each writes only its own pages plus `contrib/<ID>.md` (index lines, acronyms, open questions, timeline events, overview paragraph, core alignment notes, industry relevance, notes for other writers). Writers save each page as soon as it is researched, so an interruption (e.g. a usage limit) loses little; an interrupted writer is resumed, not restarted. If writers stall (contexts grow with every page and each step gets expensive), start **fresh finisher agents** on a cheaper model with a short addendum: never overwrite existing pages, keep the context small (search and partial reads), compact pages (source summaries 40–70 lines, legislation 40–80, concepts 25–50, analyses 60–110). In ingest #1 this finished about 330 pages after 19 full-context writers had stalled at about 150. Check every writer's report: facts taken from general knowledge must be replaced by a citation or moved to the open questions.
3. **Cross-link pass:** apply the "notes for other writers".
4. **Integration pass:** navigation pages (core start, decision-making bodies, how the core laws fit together, deadlines; Industries start; alignment matrix; cross-cutting analyses), then `python tools/merge_contrib.py --ingest <N> --date <YYYY-MM-DD> [--append]` to build `index.md`, `open-questions.md`, the glossary and the combined timeline (between `<!-- timeline:start -->` and `<!-- timeline:end -->` in `overview.md`); write `overview.md` and `log.md`.
5. `python tools/check_wiki.py`; fix everything it reports.

## 9. Query workflow
Read `index.md`, then the relevant pages; open the legal text for detail. Answer with citations (page + section). Offer to save valuable answers as an analysis (index, log, Key takeaways, rules version bump).

## 10. Lint workflow
On request (e.g. monthly or after an ingest): contradictions; stale or superseded claims; compliance dates now passed; eCFR texts older than ~12 months; Federal Register rules that may since have been amended, stayed, vacated or rescinded (add as open questions or refresh the text); orphan pages; missing concept pages and cross-references. Fix, log, run `check_wiki.py`, bump the rules version.

## 11. Versioning and the log
- `wiki/log.md` is append-only: `## [YYYY-MM-DD] <ingest | lint | analysis | structure> | <title>`, with texts, pages created/updated and decisions.
- After every change, raise the version of the rules: minor (1.0 → 1.1) for content and rule changes, major (1.x → 2.0) for a structural change; update `version`/`last_updated`, the change history and the status figures in the maintainer's master copy, and keep only one copy of it.
- With Git, commit after every ingest (`ingest: <what>`).

## 12. Relationship with the EU wiki
The EU Chemical Legislation Wiki is a separate repository with the same structure. Do not copy pages between the two; comparisons (TSCA vs REACH, HazCom vs CLP, FIFRA vs BPR) belong in a saved analysis that cites both wikis' legal texts.
