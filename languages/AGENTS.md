# Agent Rules for `languages/`

- Keep all conlang subsystem files under `languages/`; do not move them elsewhere.
- Preserve exactly one canonical `language.json` per language/stage directory.
- Preserve exactly one canonical `lexicon.csv` per language/stage directory.
- Do not fragment lexical data into extra CSV files (e.g., borrowings/compounds/paradigms splits).
- Do not store full inflected paradigms as canonical data.
- Prefer schema, documentation, and tooling changes that reinforce this model.
- Preserve stable IDs and cross-references.
- Keep starter examples minimal unless explicitly asked to elaborate.
- Do not silently rename IDs or lexicon columns without updating docs and validators.
