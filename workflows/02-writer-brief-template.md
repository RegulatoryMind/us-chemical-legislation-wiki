# Writer brief – template

> Copy this brief into each AI writer's prompt (or save it as `contrib/BRIEF.md`). Replace the ingest number, the date and `<ID>`. It is the brief used for ingest #1 (2026-12-13), with 19 parallel writers. For a single assistant doing a small ingest, drop the page registry and contribution file parts and update the hubs directly ([01 – Workflows and rules](01-workflows-and-rules.md), section 7).

---

## Shared brief: US Chemical Legislation Wiki – ingest <#N>, <YYYY-MM-DD>

You are **writer `<ID>`**, one of several parallel writers building an Obsidian-style Markdown wiki (Andrej Karpathy's "LLM Wiki" pattern) on **US federal chemical legislation**. It is the US sister of an existing EU Chemical Legislation Wiki and uses the same structure and rules, adapted to US law. Readers are regulatory and product experts – especially formulators and suppliers of detergents, cleaning, hygiene and disinfection chemicals – who need to understand quickly what each law requires and how industry (sector) laws build on the core horizontal chemical laws (TSCA, OSHA HazCom, FIFRA, EPCRA/CERCLA, RCRA, CAA/CWA/SDWA, the Hazardous Materials Regulations, CPSA/FHSA/PPPA, security and trade controls). The wiki is a research aid, not legal advice.

Today is <YYYY-MM-DD>. **Never rely on memory for content:** write only what the legal text says, with exact section numbers, values and dates. If you know or suspect a later development that the text does not show (amendment, court vacatur, stay, rescission, lapse of statutory authority, compliance-date extension), do NOT state it as fact: add it to your contribution file as an open question "verify on eCFR / Federal Register: …".

Repository root: the folder that holds `AGENTS.md` (all paths below are relative to it).

## Your assignment
- Read `contrib/assign/<ID>.txt`: your legal texts (one source summary each) and every other page you own.
- `contrib/REGISTRY.md` lists every page of the build and its owner. Create ONLY your own pages. Link freely to any page name in the registry, even if another writer creates it.
- Style reference: read one existing source summary, one legislation page and the three pages of one industry folder before writing, and follow the same shape.

## The legal texts
- `legal-texts/core-horizontal/*.md` and `legal-texts/industries/*.md` – read-only, never edit.
- They are HTML pages converted to Markdown, of four kinds:
  1. **U.S. Code chapters** (statutes; govinfo "United States Code, 2024 Edition"): cite by U.S.C. section and, where the text shows it, the Act section, e.g. `15 U.S.C. 2604(a) (TSCA sec. 5(a))`.
  2. **eCFR parts** (current regulations, "ecfr.gov/current"): cite by section, e.g. `40 CFR 711.8(b)` or `§ 711.8(b)`. Each section ends with its Federal Register history in brackets – use it for amendment dates.
  3. **Federal Register final rules** (preamble + regulatory text, e.g. "89 FR 44144"): cite by FR page using the `[[Page N]]` markers in the text, e.g. `89 FR 44150`, and the CFR section the rule adds. Preamble = EPA/OSHA explanation; the binding text is the amendatory part at the end. Find effective and compliance dates in the DATES section.
  4. **Public laws** (e.g. Lautenberg Act, Pub. L. 114-182): cite by section of the public law.
- There are **no PDF pages**: citations use section / U.S.C. / FR page instead. Each file starts with `**Original HTML:**` and `**Source URL:**` lines – record the source URL kind (eCFR current, U.S.C. 2024 edition, FR rule) in the summary; eCFR texts carry no "as of" date, so write "eCFR text downloaded <YYYY-MM> (current version at download)".
- **Never copy `[[Page N]]` markers or the `**Original HTML:**` link into wiki pages** – they would become broken wikilinks.
- **Reading large files:** never read multi-MB files end to end. Use Grep for headings (`^#`, `^##### §`), "Sec.", section titles, "effective", "compliance date", "no later than", "by [month]", "prohibit", "shall not", tables, appendices. Read the sections that matter in full. For huge lists (40 CFR 721 SNURs, 40 CFR 180 tolerances, 49 CFR 172.101 table, 21 CFR 177 polymers, 40 CFR 261 lists) describe the structure, give counts (e.g. count `##### §` headings with Grep) and representative examples, and say the page was summarised from structure.
- Check each file: does it contain what its name promises (whole part / subpart / rule)? Is it truncated? Duplicated content? Garbled tables? Record findings in the summary and as open questions.

## Wiki folders and file rules
- `wiki/sources/Chemical core horizontal law/` and `wiki/sources/Chemical industries law/`: one `<legal text file name> - summary.md` per text (exact file name without `.md`, plus ` - summary`).
- `wiki/legislation/Core horizontal/`, `wiki/legislation/Industries/`, `wiki/concepts/`, `wiki/entities/`, `wiki/analyses/Core horizontal legislation/`, `wiki/analyses/Industries/<Industry>/` – exactly as in the registry.
- File name = page name + `.md`. Never use `\ / : * ? " < > |` in names.
- Links: plain Obsidian wikilinks `[[Page Name]]` (exact registry name or legal-text file name, no folder, no `.md`); alias allowed `[[Page Name|text]]`. No Markdown links between wiki pages. External URLs only if they appear in the legal text (prefer none).
- Source summaries link their legal text as `[[<legal text file name>]]`.
- Every factual claim cites a page: `(Source: [[<text> - summary]], 40 CFR 711.8(b))`; in source summaries cite the legal text: `(Source: [[<text>]], § 711.8(b))`. When you need a text owned by another writer, read the legal text yourself and cite that text's summary page name from the registry.
- English; keep official titles and citations. No personal data, no company names of the wiki's maintainers, no feedback or contact boxes.

## Frontmatter (every page)
```yaml
---
type: source | legislation | concept | entity | analysis
title: <Page Name>
status: in force | amended | repealed | proposed | final rule (published) | guidance | n/a
jurisdiction: US
reference: <e.g. 15 U.S.C. 2601 et seq.; Pub. L. 94-469 | 40 CFR Part 711; 76 FR 54933, 6 Sept 2011 | 89 FR 44144, 20 May 2024>
effective_date: <YYYY-MM-DD or n/a>
last_verified: <today>
sources: [[<summary page>]], [[...]]
tags: [<see tags>]
---
```
Tags: `core-horizontal` or `industry`; one industry tag where relevant (`detergents`, `cosmetics`, `food-contact`, `food-safety`, `packaging`, `drinking-water`, `pesticides`, `paints-coatings`, `chemical-manufacturing`, `medicinal-products`, `medical-devices`, `toys`, `textiles`, `pulp-paper`, `batteries`); plus topic tags (`tsca`, `osha`, `hazcom`, `fifra`, `epcra`, `cercla`, `rcra`, `caa`, `cwa`, `sdwa`, `hmr`, `cpsc`, `fda`, `ftc`, `security`, `pfas`, `waste`, `worker-protection`, `labelling`, `voc`, `transport` …).

## Page templates
**Source summary** – H1 = page name, then `**Legal text:** [[<text>]] · <kind: U.S. Code chapter | eCFR part | Federal Register final rule | public law> · folder: <core-horizontal | industries>`. Sections: Identity (title, citation, agency, authority, FR history / enactment and key amendments visible in the text) · Structure (subparts / sections with their numbers) · Key content (cited bullets) · Key dates · Relevance for chemical formulators and suppliers · Links to other legislation (core ↔ industry) · Transcription and content notes · Related pages. 60–150 lines.

**Legislation page** – under the H1 a group note: `> **Group:** Core horizontal legislation | Industry: <industry>. **New to this area?** Start at [[Core horizontal legislation - start here]] (or the industry start page). Acronyms: [[Acronyms and glossary]]`. Sections: In one paragraph · Scope (and exclusions) · Key obligations (table: Obligation | Who | Section | Date) · Key definitions · Dates and deadlines · Amendments and what supersedes what · How it links to core horizontal legislation (sector acts) **or** How sector laws build on it (core acts) · Relevance for formulators and suppliers · Related acts. 70–160 lines. A legislation page that groups several CFR parts or rules covers each of them.

**Concept / entity pages** – H1, a short definition paragraph, then the sections that fit (legal basis, how it works, thresholds, where it appears in other laws, related pages), with citations. 40–100 lines.

**Analysis page** – directly under the H1:
```
> **Key takeaways**
> *What this page is for: <one line>.*
> - **Status:** ...
> - **Impact on products, labels or dossiers:** ...
> - **Deadlines:** ...
> - **Link to core law:** ...
> - **Open risk:** ...
```
(3–5 bullets, grounded in the page, no citations inside the box.)

**Industry folders** – three pages:
1. `<Industry> - start here`: the industry in one paragraph; **Major requirements at a glance** (Requirement | Legal basis (act + section) | Who must comply | When | Core law it relies on; 8–15 rows); reading order; question-to-page table; detailed pages; agencies involved; environmental and safety claims (FTC Green Guides link where relevant).
2. `<Industry> - alignment with core horizontal legislation`: **Alignment map** (Core law | Relationship | How the sector law uses or interprets it | Sector-law section | Practical consequence) using the codes Builds on / Lex specialis / Excluded / Stricter / Parallel / Trigger, with rows at least for TSCA, OSHA HazCom, FIFRA, EPCRA/CERCLA, RCRA, CAA/CWA (where relevant), DOT HMR, CPSA/FHSA/PPPA, plus one row "FTC Green Guides (environmental claims)"; **Interpretation insights** (5–10; e.g. TSCA's "chemical substance" excludes pesticides, foods, food additives, drugs, cosmetics and devices – check 15 U.S.C. 2602(2)(B); HazCom exemptions for FIFRA- and FDCA-labelled products and consumer products – check 29 CFR 1910.1200(b)); **Environmental and safety claims** (what the Green Guides and sector rules say about claims for this industry, or why little applies); gaps and frictions; what to check when a core law changes.
3. `<Industry> - deadlines and action checklist`: timeline table (Date | What happens | Legal basis | Source) and a `- [ ]` checklist grouped *Now / Next 12 months / Later* (relative to today). Dates already passed are marked "(applies since …)".

## Contribution file `contrib/<ID>.md`
Exactly these sections, in this order and format (a script merges them):
- `## Index lines` – `- [[Page]] - one-line summary` for EVERY page you created, under `### <wiki folder>` sub-headings (e.g. `### sources/Chemical core horizontal law`).
- `## Acronyms` – a table `| Acronym | Meaning | Main page |` (main page as `[[...]]`).
- `## Open questions` – a numbered list `1. **<short topic>** – <text> (Page: [[...]])`: contradictions, gaps, partial/duplicate/truncated texts, garbled tables, dates to verify, suspected later developments.
- `## Timeline events` – table `| Date (YYYY-MM-DD) | Event | Act | Source page |` (source page as `[[...]]`).
- `## Overview paragraph` – one paragraph about your acts for `overview.md`.
- `## Core alignment notes` – one line per act: which core laws it references, defers to, excludes or tightens (with section).
- `## Industry relevance` – which industries each of your acts affects and how (one line each).
- `## Notes for other writers` – `- To <ID> (<page>): <note>`.

## Quality bar
- Tables of obligations with section numbers and dates beat prose. Exact thresholds, values and dates.
- Every page: frontmatter, H1 = page name, at least 3 wikilinks, citations.
- Before finishing, check with a quick script or Grep that every `[[link]]` in your pages resolves to a registry page name, one of your pages or a legal-text file name (`legal-texts/**/*.md` stems). Fix any that do not.
- Final reply (under 150 words): pages written (count), open questions (count), anything the integrator must know.
