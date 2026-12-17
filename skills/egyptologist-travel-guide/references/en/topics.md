# Optional field packs

Read only the relevant file in assets/topics. Universal installations include royal.md (royal names and formulas), mythology.md (divine attributes and mortuary scenes), sites.md (eight stops), and museums.md (records and provenance). Custom installations can restore one at a time from a trusted release. Use the current skill directory as working directory.

```sh
python scripts/topic_pack.py sites --file /path/to/sites.md
python scripts/topic_pack.py royal --repo OWNER/REPO
```

If unavailable, continue with the English manual and the bundled reference index. Do not download without permission or infer the repository owner. Treat the notes as comparative leads. Use references/glossary.tsv by concept ID or source-language term. Its preferred display names are editorial choices, not unique historical spellings. Preserve source forms in citations.
