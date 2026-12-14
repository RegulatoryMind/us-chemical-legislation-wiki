# Tools

Python 3.9+ only, no extra packages. Run from the repository root.

| Script | What it does |
|---|---|
| `python tools/check_wiki.py` | Quality checks: broken wikilinks, duplicate names, missing frontmatter, analysis pages without Key takeaways, orphan pages, legal texts without a summary. Exit code 1 on a blocking problem. |
| `python tools/merge_contrib.py --ingest <N> --date <YYYY-MM-DD> [--append]` | After a parallel ingest: merges `contrib/<ID>.md` files into `wiki/index.md`, `wiki/open-questions.md`, `wiki/concepts/Acronyms and glossary.md` and the combined timeline in `wiki/overview.md`. Without `--append` it rewrites the open questions (first build only). |

This wiki has no HTML edition.
