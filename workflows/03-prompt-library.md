# Prompt library

Copy-paste prompts for an AI assistant opened in this repository folder (Claude Code, GitHub Copilot agent mode, Cursor, Codex …). Most tools read [`AGENTS.md`](../AGENTS.md) automatically; if not, start with prompt 0.

### 0. Load the rules
```
Read AGENTS.md and workflows/01-workflows-and-rules.md. Confirm in 5 bullets how the wiki is organised and which rules you must follow before changing any page.
```

### 1. Ask a question (with citations)
```
Using the wiki (start from wiki/index.md), answer: <your question>.
Cite wiki pages and the section (U.S.C., CFR § or FR page) for every fact. If the wiki does not cover it, say so and tell me which legal text to check. Do not answer from memory.
```
Examples:
- *Does a hard-surface disinfectant need FIFRA registration, and what does HazCom still require for it?*
- *Which TSCA section 6 rules restrict solvents used in cleaners and degreasers, and from when?*
- *What PFAS obligations exist under TSCA, CERCLA and SDWA, and who must act?*
- *When is a household cleaner a "hazardous substance" under the FHSA, and when does it need child-resistant packaging?*

### 2. Save an answer as an analysis
```
Save your last answer as a new analysis page in wiki/analyses/<folder>/ following the page rules (frontmatter, Key takeaways box, citations). Add it to wiki/index.md, append a log entry, run python tools/check_wiki.py and raise the rules version.
```

### 3. Ingest new legal texts
```
I added new legal texts to legal-texts/<core-horizontal|industries>/. Run the ingest workflow (workflows/01-workflows-and-rules.md, section 7): find the new texts, check what each really contains, write the source summaries, create or update the legislation, concept and analysis pages, update the navigation pages and hubs, append to the log, run python tools/check_wiki.py, raise the rules version and report.
```

### 4. Large ingest with parallel agents
```
I added <N> new legal texts. Follow section 8 of workflows/01-workflows-and-rules.md: write contrib/REGISTRY.md and contrib/assign/<ID>.txt, brief <k> writers with workflows/02-writer-brief-template.md, run them in parallel, then a cross-link pass, the integration pass and python tools/merge_contrib.py --ingest <N> --date <today> --append. Finish with python tools/check_wiki.py.
```

### 5. Lint the wiki
```
Run the lint workflow (section 10): contradictions, superseded claims, compliance dates that have now passed, Federal Register rules that may since have been amended, stayed or vacated, orphan pages, missing concept pages and cross-references. Fix what you can, add the rest to wiki/open-questions.md, log it, run python tools/check_wiki.py and raise the rules version.
```

### 6. Add a new industry
```
Add the industry "<name>". Its sector laws are <files in legal-texts/industries/>. Create the three industry pages, add a row to "Industries - start here" and to the alignment matrix, and update the hubs.
```

### 7. Make the analyses yours
```
Rewrite the Key takeaways box of every page in wiki/analyses/Industries/<Industry>/ for <your role>. Keep every bullet grounded in the page, keep the box format, change nothing else.
```

### 8. Check a product against the wiki
```
My product: <type, intended use and claims, key ingredients with CAS numbers, packaging, sales channel (consumer / institutional / industrial)>. Using the wiki, list which core horizontal and sector laws apply (TSCA, FIFRA, HazCom, FHSA/PPPA, DOT HMR, FDA …), the main obligations with section and deadline, and the open risks. Mark every point you could not confirm from the wiki.
```
