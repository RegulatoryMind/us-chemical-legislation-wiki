<div align="center">

# 🧪 US Chemical Legislation Wiki

**190 US federal chemical legal texts in clean Markdown + a 481-page, fully cited wiki that explains how they fit together.**

Built for regulatory affairs experts, product stewards, formulators and anyone building **AI tools on US chemical law**.

[![Live website](https://img.shields.io/badge/🌐_Live_website-legislationwiki.com/us-0a66c2?style=for-the-badge)](https://legislationwiki.com/us/chemicals/)

![Legal texts](https://img.shields.io/badge/legal_texts-190-2e7d32)
![Wiki pages](https://img.shields.io/badge/wiki_pages-481-6a1b9a)
![Industries](https://img.shields.io/badge/industries-15-ef6c00)
![Acronyms](https://img.shields.io/badge/acronyms-264-00838f)
![Broken links](https://img.shields.io/badge/broken_links-0-brightgreen)
![Format](https://img.shields.io/badge/format-Markdown_%7C_Obsidian-black)

[**Get the legal texts**](#1-download-the-legal-texts-for-your-ai-project) · [**Use the wiki**](#2-use-the-wiki-and-its-analyses) · [**Build your own**](#3-build-and-grow-your-own-wiki-with-ai) · [**See it live**](https://legislationwiki.com/us/chemicals/) · [**EU edition**](https://github.com/RegulatoryMind/eu-chemical-legislation-wiki) · [**UK edition**](https://github.com/RegulatoryMind/uk-chemical-legislation-wiki) · [**China edition**](https://github.com/RegulatoryMind/cn-chemical-legislation-wiki)

</div>

---

## Why this exists

US chemical compliance is spread over many federal statutes, each with its own agency and its own part of the Code of Federal Regulations: TSCA, OSHA Hazard Communication, FIFRA, EPCRA and CERCLA, RCRA, the Clean Air, Clean Water and Safe Drinking Water Acts, the Hazardous Materials Regulations, the consumer product laws (CPSA, FHSA, PPPA, CPSIA) and the FDA and FTC regimes. They exclude, reference and overlap each other, and claims and end use often decide which one applies.

This repository gives you three things, free to reuse:

| | What you get | Who it is for |
|---|---|---|
| 📄 | **[`legal-texts/`](legal-texts/)** – 190 US federal legal texts (U.S. Code chapters, eCFR parts, Federal Register final rules, public laws) in Markdown (≈76 MB) | Anyone building RAG, chatbots, agents or search over US chemical law |
| 🧠 | **[`wiki/`](wiki/index.md)** – 481 interlinked pages: a summary of every text, 161 legislation pages, 49 concepts, 13 agency pages, 64 analyses across 15 industries, every claim cited to U.S.C. section, CFR section or FR page | Regulatory experts who want the analysis, not just the text |
| ⚙️ | **[`workflows/`](workflows/) + [`tools/`](tools/)** – the method used to build and maintain the wiki with an AI assistant, ready to copy | Experts who want to build the same thing for their own sector or country |

🌐 **See it online at [legislationwiki.com/us](https://legislationwiki.com/us/chemicals/)** – the same knowledge base published as a searchable website, next to the [EU](https://legislationwiki.com/eu/) and [UK](https://legislationwiki.com/uk/chemicals/) editions.

🇪🇺 **Sister repository:** [EU Chemical Legislation Wiki](https://github.com/RegulatoryMind/eu-chemical-legislation-wiki) – 101 EU acts (REACH, CLP, BPR, EU Ecolabel …) with the same structure.

🇬🇧 **Sister repository:** [UK Chemical Legislation Wiki](https://github.com/RegulatoryMind/uk-chemical-legislation-wiki) – 67 UK texts (UK REACH, GB CLP, GB BPR, COSHH, COMAH, waste and water law …) with a Great Britain / Northern Ireland / EU divergence analysis, also online at [legislationwiki.com/uk](https://legislationwiki.com/uk/chemicals/).

🇨🇳 **Sister repository:** [China Chemical Legislation Wiki](https://github.com/RegulatoryMind/cn-chemical-legislation-wiki) – 12 texts of mainland China (Ecological Environment Code, new chemical substances, hazardous chemicals, pesticides, cosmetics …) with every wiki page in English and Simplified Chinese, also online at [legislationwiki.com/ch](https://legislationwiki.com/ch/chemicals/).

---

## What's covered

### Core horizontal legislation (applies to every sector)

TSCA (Lautenberg Act; Inventory, new chemicals and SNURs, CDR and PFAS reporting, risk evaluation, section 6 bans of methylene chloride, PCE, TCE, carbon tetrachloride, chrysotile asbestos and five PBTs; PCBs, asbestos, lead paint) · OSH Act, Hazard Communication (2024 update to GHS Rev. 7), Subpart Z exposure limits, PSM, HAZWOPER · FIFRA and 40 CFR 152–180 (registration, labelling, antimicrobials, tolerances) · EPCRA, TRI, CERCLA (incl. PFOA/PFOS), Risk Management Program · RCRA · Clean Air Act (NESHAP, ozone-depleting substances, HFC phasedown, VOC rules) · Clean Water Act · Safe Drinking Water Act (incl. the 2024 PFAS and lead rules) · Hazardous Materials Regulations (49 CFR 171–180) · CPSA, FHSA, PPPA, CPSIA · CFATS, Chemical Weapons Convention Act, DEA listed chemicals, explosives, mercury export ban.

No voluntary ecolabel layer is included yet; environmental claims are covered through the FTC Green Guides.

### 15 industries

Each industry has three ready-to-use analysis pages: **start here** (major requirements at a glance), **alignment with core horizontal legislation** (how the sector law builds on, displaces, excludes or tightens TSCA, HazCom, FIFRA …) and **deadlines and action checklist**.

| | | |
|---|---|---|
| [Batteries and mercury-containing products](wiki/analyses/Industries/Batteries%20and%20mercury-containing%20products/Batteries%20and%20mercury-containing%20products%20-%20start%20here.md) | [Chemical manufacturing](wiki/analyses/Industries/Chemical%20manufacturing/Chemical%20manufacturing%20-%20start%20here.md) | [Cosmetics and personal care](wiki/analyses/Industries/Cosmetics%20and%20personal%20care/Cosmetics%20and%20personal%20care%20-%20start%20here.md) |
| [Detergents and cleaning products](wiki/analyses/Industries/Detergents%20and%20cleaning%20products/Detergents%20and%20cleaning%20products%20-%20start%20here.md) | [Drinking water and water treatment](wiki/analyses/Industries/Drinking%20water%20and%20water%20treatment/Drinking%20water%20and%20water%20treatment%20-%20start%20here.md) | [Food contact materials](wiki/analyses/Industries/Food%20contact%20materials/Food%20contact%20materials%20-%20start%20here.md) |
| [Food safety, additives and residues](wiki/analyses/Industries/Food%20safety%2C%20additives%20and%20residues/Food%20safety%2C%20additives%20and%20residues%20-%20start%20here.md) | [Medical devices](wiki/analyses/Industries/Medical%20devices/Medical%20devices%20-%20start%20here.md) | [Medicinal products](wiki/analyses/Industries/Medicinal%20products/Medicinal%20products%20-%20start%20here.md) |
| [Packaging and consumer labelling](wiki/analyses/Industries/Packaging%20and%20consumer%20labelling/Packaging%20and%20consumer%20labelling%20-%20start%20here.md) | [Paints, coatings and solvents](wiki/analyses/Industries/Paints%2C%20coatings%20and%20solvents/Paints%2C%20coatings%20and%20solvents%20-%20start%20here.md) | [Pesticides and agrochemicals](wiki/analyses/Industries/Pesticides%20and%20agrochemicals/Pesticides%20and%20agrochemicals%20-%20start%20here.md) |
| [Pulp, paper and board](wiki/analyses/Industries/Pulp%2C%20paper%20and%20board/Pulp%2C%20paper%20and%20board%20-%20start%20here.md) | [Textiles and apparel](wiki/analyses/Industries/Textiles%20and%20apparel/Textiles%20and%20apparel%20-%20start%20here.md) | [Toys and children's products](wiki/analyses/Industries/Toys%20and%20children%27s%20products/Toys%20and%20children%27s%20products%20-%20start%20here.md) |

The full list of the 190 legal texts is in **[legal-texts/README.md](legal-texts/README.md)**.

---

## 1. Download the legal texts for your AI project

The fastest way: **Code → Download ZIP** at the top of this page, then take the `legal-texts/` folder. Or with Git:

```bash
git clone https://github.com/RegulatoryMind/us-chemical-legislation-wiki.git
```

One Markdown file per source, named by citation and short title (e.g. `40 CFR Part 751 - TSCA - Regulation of certain chemical substances and mixtures under section 6.md`). Federal Register rules keep `[[Page N]]` markers, so your AI can cite the **FR page**; U.S. Code and eCFR texts are cited by **section**.

```python
import pathlib, re

for f in pathlib.Path("legal-texts").rglob("*.md"):
    text = f.read_text(encoding="utf-8")
    # split on CFR / U.S.C. section headings and keep the citation as metadata
    for section in re.split(r"\n(?=#+ )", text):
        doc = {"source": f.stem, "text": section}
        # -> embed `doc` into your vector store
```

Tip: the wiki's **source summaries** (`wiki/sources/`) make excellent high-level chunks to retrieve first, before the full legal text.

## 2. Use the wiki and its analyses

**Option A – Read on GitHub.** Start at [`wiki/index.md`](wiki/index.md) or one of these:

- 🧭 [Core horizontal legislation – start here](wiki/analyses/Core%20horizontal%20legislation/Core%20horizontal%20legislation%20-%20start%20here.md)
- 🔗 [How the core laws fit together](wiki/analyses/Core%20horizontal%20legislation/Core%20horizontal%20legislation%20-%20how%20the%20core%20laws%20fit%20together.md)
- 🏭 [Industries – start here](wiki/analyses/Industries/Industries%20-%20start%20here.md) and the [alignment matrix](wiki/analyses/Industries/Industries%20-%20alignment%20matrix%20with%20core%20horizontal%20legislation.md)
- 📅 [Core deadlines and action checklist](wiki/analyses/Core%20horizontal%20legislation/Core%20horizontal%20legislation%20-%20deadlines%20and%20action%20checklist.md)
- 🧴 [PFAS across US federal law](wiki/analyses/Core%20horizontal%20legislation/PFAS%20across%20US%20federal%20law.md) · [TSCA section 6 – banned and restricted chemicals](wiki/analyses/Core%20horizontal%20legislation/TSCA%20section%206%20-%20banned%20and%20restricted%20chemicals%20and%20their%20deadlines.md) · [HazCom 2024 – what changes](wiki/analyses/Core%20horizontal%20legislation/HazCom%202024%20-%20what%20changes%20for%20classification%2C%20labels%20and%20SDS.md)
- 📖 [Overview](wiki/overview.md) with a combined timeline of 335 dated events
- 🔤 [Acronyms and glossary](wiki/concepts/Acronyms%20and%20glossary.md) (264 acronyms) · ❓ [Open questions](wiki/open-questions.md) (235 known gaps and points to verify)

> GitHub does not turn `[[wikilinks]]` into links. For clickable navigation use Option B or C.

**Option B – Open in Obsidian (recommended).** Install [Obsidian](https://obsidian.md/) (free) → *Open folder as vault* → choose this repository folder. All 481 pages and 190 legal texts are linked, with graph view and backlinks.

**Option C – Browse the website.** The same wiki is online at [legislationwiki.com/us](https://legislationwiki.com/us/chemicals/), with search and clickable links.

**Option D – Ask an AI.** Open the folder in Claude Code, GitHub Copilot, Cursor or Codex. The [`AGENTS.md`](AGENTS.md) file tells the assistant how the wiki is organised, so you can simply ask *"Which TSCA section 6 rules affect my degreaser, and by when?"* and get an answer with citations. More prompts are in the [prompt library](workflows/03-prompt-library.md).

### What a page looks like

Every analysis page opens with a **Key takeaways** box, then cites every fact:

> **Key takeaways**
> *What this page is for: showing which core law governs which part of a cleaning or disinfecting product, and where the sector rules take over.*
> - **Status:** there is no detergent sector act; the "sector" rules are CPSC labelling and packaging, EPA VOC and effluent rules, FTC labelling and claims, and FDA sanitizer listings – all running alongside the core laws.
> - **Impact on products, labels or dossiers:** one formulation can need a FHSA label, a HazCom label and SDS, a FIFRA label and a DOT label, depending on customer and claim.
> - **Link to core law:** TSCA 15 U.S.C. 2602(2)(B) excludes pesticides, cosmetics, drugs and food; FIFRA 40 CFR 152.10 turns on the claim.
> - **Open risk:** claims drift (a cleaner described as "antibacterial") moves a product into FIFRA or FDCA.

*(from [Detergents and cleaning products – alignment with core horizontal legislation](wiki/analyses/Industries/Detergents%20and%20cleaning%20products/Detergents%20and%20cleaning%20products%20-%20alignment%20with%20core%20horizontal%20legislation.md))*

## 3. Build and grow your own wiki with AI

The wiki follows the **[LLM Wiki pattern](https://gist.github.com/karpathy/442a6bf555914893e9891c11519de94f)** described by **Andrej Karpathy**: you collect the raw sources, an AI assistant writes and maintains an interlinked Markdown wiki, and strict rules (citations, open questions, no guessing) keep it honest.

```mermaid
flowchart LR
    A[U.S. Code · eCFR ·<br/>Federal Register] -->|convert| B[legal-texts/<br/>Markdown]
    B -->|ingest with AI| C[wiki/sources<br/>one summary per text]
    C --> D[wiki/legislation<br/>concepts · entities]
    D --> E[wiki/analyses<br/>core + 15 industries]
    E --> F[hubs: index · overview<br/>log · open questions]
```

| File | Use it to |
|---|---|
| [01 – Workflows and rules](workflows/01-workflows-and-rules.md) | The full operating guide: structure, page rules, ingest, parallel writers, query, lint, versioning |
| [02 – Writer brief template](workflows/02-writer-brief-template.md) | Brief for one AI writer, or for several parallel AI agents on a large ingest |
| [03 – Prompt library](workflows/03-prompt-library.md) | Copy-paste prompts: ingest new rules, ask questions, lint, add an industry |
| [AGENTS.md](AGENTS.md) | Short schema that AI coding assistants read automatically |
| [tools/](tools/) | `check_wiki.py` (link and quality checks) and `merge_contrib.py` (merges parallel writers' work into the hub pages) |

---

## Repository layout

```
us-chemical-legislation-wiki/
├── legal-texts/                 190 US federal legal texts in Markdown
│   ├── core-horizontal/         136 texts
│   └── industries/              54 texts
├── wiki/                        481 wiki pages (Obsidian-compatible)
│   ├── index.md · overview.md · log.md · open-questions.md
│   ├── sources/                 one summary per legal text
│   ├── legislation/             one page per act or rule (core, industries)
│   ├── concepts/  entities/     cross-cutting topics, agencies and bodies
│   └── analyses/                core analyses + 15 industry folders
├── workflows/                   how to build and maintain the wiki with AI
├── tools/                       check_wiki.py · merge_contrib.py
├── AGENTS.md                    instructions for AI assistants
└── .obsidian/                   ready-made Obsidian settings
```

## Quality and limits – please read

- **Research aid, not legal advice.** Texts were converted automatically and the wiki was written with an AI assistant under strict citation rules. Always check the authoritative text on [eCFR](https://www.ecfr.gov/), [govinfo](https://www.govinfo.gov/) or the [Federal Register](https://www.federalregister.gov/) before relying on an obligation, limit value or date.
- **Federal law only.** State law (e.g. California Proposition 65, state PFAS laws) is not covered.
- **Status date:** December 2026. Later amendments, stays and vacaturs may not be reflected.
- **Known gaps are documented, not hidden:** 235 numbered items in [`wiki/open-questions.md`](wiki/open-questions.md).

## Acknowledgements

- **[LLM Wiki](https://gist.github.com/karpathy/442a6bf555914893e9891c11519de94f)** by **Andrej Karpathy** – the idea this project is built on: immutable raw sources, an LLM-maintained Markdown wiki, a schema file (`AGENTS.md`), and the ingest / query / lint operations with `index.md` and `log.md`. This repository applies that pattern to US federal chemical law and adds legal citations (U.S.C., CFR, FR page), an open-questions register, the industry alignment structure and parallel AI writers.
- **[govinfo](https://www.govinfo.gov/)**, **[eCFR](https://www.ecfr.gov/)** and the **[Federal Register](https://www.federalregister.gov/)** – the official sources of every legal text.

## Contributing

Corrections and new rules are welcome. Open an issue or a pull request, and follow the page rules in [workflows/01-workflows-and-rules.md](workflows/01-workflows-and-rules.md). Before submitting, run `python tools/check_wiki.py`.

## License

- **Legal texts** (`legal-texts/`): works of the US Government, not subject to copyright in the United States (17 U.S.C. 105). Only the official publications are authoritative.
- **Wiki and workflows** (`wiki/`, `workflows/`, `AGENTS.md`): [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) – free to use and adapt with attribution.
- **Tools** (`tools/`): MIT.

See [LICENSE.md](LICENSE.md).

**How to cite:** *US Chemical Legislation Wiki (2026). Legislation Wiki – [https://legislationwiki.com/us/](https://legislationwiki.com/us/chemicals/).*

<div align="center">

⭐ **If this saves you time, please star the repository and share it with your regulatory colleagues.** ⭐

[legislationwiki.com](https://legislationwiki.com/)

</div>
