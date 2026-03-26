# Workflow

## Standard onboarding workflow for a new language/stage

1. Copy `languages/data/template_language/`.
2. Rename the copied directory to a lowercase snake_case language/stage name.
3. Fill out `language.json` metadata (`id`, stage, parent linkage, status, completeness).
4. Define grammar/rule systems in `language.json` (phonology, morphology, syntax, etc.).
5. Populate lemma-level entries in `lexicon.csv`.
6. Add commentary in `docs/` (`grammar_notes.md`, `open_questions.md`, `examples.md`, `translation_policy.md`).
7. Run the validator.
8. Commit with a message that summarizes canonical data and validation changes.

## When to use JSON, CSV, and Markdown

- Use **JSON** (`language.json`) for canonical structured non-lexical language modeling and rule systems.
- Use **CSV** (`lexicon.csv`) for canonical lexical entries and lexical metadata.
- Use **Markdown** (`docs/*.md`) for commentary, rationale, unresolved issues, and worked examples.

## Inflection policy

Do not store full paradigms as canonical data. Inflected forms should normally be derived from:
- lexical lemmas in `lexicon.csv`,
- inflection + morphophonemic rules in `language.json`,
- lexeme-specific irregular overrides in `language.json`.
