---
type: hub
title: log
status: n/a
jurisdiction: US
reference: n/a
effective_date: n/a
last_verified: 2026-12-14
sources: n/a
tags: [hub]
---

# log

Append-only chronological log of the US Chemical Legislation Wiki. Newest entries at the bottom. See [[index]], [[overview]] and [[open-questions]].

## [2026-12-13] structure | Wiki created
- Repository `us-chemical-legislation-wiki` set up as the US sister of the EU Chemical Legislation Wiki, with the same layers: `legal-texts/` (immutable), `wiki/`, `tools/`, `workflows/`, `AGENTS.md`.
- Structure decided: **Core horizontal legislation** (mandatory federal law; no voluntary ecolabel layer, as EPA Safer Choice is not in the legal texts) and **15 industries**, each with three analysis pages (start here; alignment with core horizontal legislation; deadlines and action checklist). The EU wiki's "EU Ecolabel relationship" section is replaced by an "Environmental and safety claims" section and a row for the FTC Green Guides in every alignment map.
- No HTML edition is built for this wiki.
- Citation scheme adapted to US texts (no PDF pages): U.S.C. sections, CFR sections and Federal Register pages.

## [2026-12-14] ingest | Ingest #1 – 190 US federal legal texts
- **Legal texts:** 190 Markdown files copied from the US staging folders: 136 in `legal-texts/core-horizontal/` (U.S. Code chapters, eCFR parts of 40, 29, 49, 16, 21, 27 and 6 CFR, Federal Register final rules, the Lautenberg Act) and 54 in `legal-texts/industries/` (FDA, FTC, CPSC, EPA sector rules and statutes). No byte-identical duplicates.
- **Method:** page registry of 481 pages; 19 parallel writers (W01–W19) by area, then fresh finisher writers for the unfinished parts after usage-limit interruptions, then two integrators (I1 core navigation and cross-cutting pages; I2 industries navigation, alignment matrix and detergents) and a hub merge with `tools/merge_contrib.py`.
- **Pages created:** 190 source summaries; legislation pages for every act or group of related CFR parts (core horizontal and industries); concept and entity pages; 13 core topic analyses plus the four core navigation pages; Industries start page and alignment matrix; 15 industries × 3 pages; hubs (index, overview with the combined timeline, log, open questions) and the Acronyms and glossary.
- **Decisions:** suspected later developments not visible in the texts (e.g. CFATS statutory authority, compliance-date changes of the HazCom 2024 rule, the 2024 RMP, PFAS NPDWR and LCRI rules, TSCA section 6 rules, TSCA fee authority after FY2026) are recorded as open questions, never stated as fact.
- **Tools:** `check_wiki.py` and `merge_contrib.py` read files through the Windows long-path prefix, because one source summary path (40 CFR Part 267) exceeds 260 characters.
