# Languages Subsystem

This `languages/` subtree is the dedicated conlang subsystem for the broader worldbuilding repository. All language-related canonical data, documentation, and tooling must stay inside this directory so language work remains self-contained and does not spill into unrelated top-level project areas.

## Purpose

The subsystem provides:
- canonical language/stage data for structured analysis and generation,
- human-readable commentary for interpretation and editorial context,
- lightweight validation tooling for repository hygiene.

## Canonical vs Commentary Split

### Canonical data (machine + human source of truth)
Each language or historical stage under `languages/data/<language_or_stage>/` has exactly:
- `language.json` — single holistic, canonical non-lexical description,
- `lexicon.csv` — single canonical lexical table.

### Commentary (non-canonical explanatory prose)
Markdown files in `languages/docs/` and per-language `docs/` folders contain:
- explanatory notes,
- open questions,
- examples,
- policy commentary.

## One-JSON / One-CSV Model

This subsystem intentionally uses one canonical JSON and one canonical CSV per language/stage. It avoids fragmentation across many micro-files and avoids separate lexical tables for borrowings, compounds, paradigms, etc. Lexical diversity is modeled through fields inside one lexicon table.

## Why Paradigms Are Generated

Full inflected paradigms are not stored as canonical data. Instead, forms should be generated from:
- lemmas in `lexicon.csv`,
- inflection and morphophonemic rules in `language.json`,
- lexeme-specific overrides in `language.json`.

This keeps canonical data compact, auditable, and extensible.

## Multi-language / Multi-stage Representation

`languages/data/` can contain multiple sibling directories, each representing either:
- a distinct language,
- or a distinct historical stage of a language.

Each such directory follows the same invariant structure (`language.json` + `lexicon.csv` + docs).
