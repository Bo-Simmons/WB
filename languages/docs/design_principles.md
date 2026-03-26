# Design Principles

## 1) One canonical holistic JSON per language/stage
Each language/stage has exactly one canonical `language.json` that centralizes non-lexical structured data (phonology, morphology, syntax, pragmatics, sociolinguistics, diachrony, translation policy hooks).

## 2) One canonical lexical CSV per language/stage
Each language/stage has exactly one canonical `lexicon.csv` holding lexical entries of all types (lexemes, affixes, clitics, particles, compounds, idioms, etc.).

## 3) Rules over stored outputs
Canonical storage should prioritize rules, constraints, and analyses over bulk generated outputs.

## 4) Generated inflection over stored paradigms
Inflected forms are derived from lemmas + rule systems + morphophonemics + overrides, rather than stored as exhaustive canonical paradigms.

## 5) Stable IDs
IDs are durable references that enable linking between grammar objects and lexical entries over time.

## 6) References over duplication
Use index/reference sections to surface key IDs and categories; avoid duplicating whole analyses in multiple places.

## 7) Explicit uncertainty
Competing analyses, partial confidence, and unresolved questions should be represented explicitly rather than hidden.

## 8) Descriptive data first, generation second
Canonical data should first encode what is known/described. Downstream generation pipelines should consume that data, not replace it.

## 9) Canonical data vs commentary
Structured canonical files (`language.json`, `lexicon.csv`) are source of truth. Markdown commentary provides interpretation and context.

## 10) AI coherence and retrieval reliability
A consistent one-JSON/one-CSV model improves:
- retrieval for AI assistants,
- deterministic parsing and validation,
- lower ambiguity during generation/translation workflows.
