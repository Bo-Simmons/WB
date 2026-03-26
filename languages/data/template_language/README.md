# Template Language/Stage Directory

This directory models one language or one historical stage.

## Canonical files
- `language.json`: canonical structured description for all non-lexical language data.
- `lexicon.csv`: canonical lexical source for all lexical entries.

## Commentary files
Markdown files in `docs/` provide explanatory notes, open questions, and examples. They are not canonical substitutes for structured data.

## Inflection storage policy
Do not store full inflected paradigms as canonical data. Generate inflected forms from:
- lemma entries in `lexicon.csv`,
- inflection and morphophonemic rules in `language.json`,
- lexeme-specific overrides in `language.json`.
