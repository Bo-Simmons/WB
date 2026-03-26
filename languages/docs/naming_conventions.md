# Naming Conventions

## Directory naming
- Use lowercase snake_case for directories.
- Language/stage directories under `languages/data/` should be stable and descriptive (e.g., `proto_riveric`, `riveric_classical`, `riveric_modern_standard`).

## Stable ID prefixes
Use consistent prefixes across the subsystem:
- `feat_` for grammatical features,
- `infl_` for inflection classes/rules,
- `reg_` for registers,
- `dial_` for dialects,
- `sc_` for sound changes,
- `lexclass_` for lexical classes,
- `lex_` for lexicon entries.

## File naming
- Keep filenames lowercase with underscores where needed.
- Canonical filenames are fixed:
  - `language.json`
  - `lexicon.csv`

## JSON key naming
- Use `snake_case` keys consistently.
- Keep IDs in dedicated `id` fields; avoid embedding IDs in free text.

## Historical stage naming
- Prefer explicit stage labels in metadata and directory names (`proto`, `early`, `classical`, `late`, `modern`, etc.).
- If chronology is uncertain, preserve a stable stage label and document uncertainty in notes.

## Cross-file consistency
- IDs in `language.json` must match references in `lexicon.csv` (e.g., `inflection_class_id`, `register_id`, `lexical_class_id`).
- Do not rename IDs/columns without synchronized updates to schema/spec/validator/docs.
