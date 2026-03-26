# Lexicon CSV Specification (Canonical)

This file defines the single canonical lexical table format for each language/stage: `lexicon.csv`.

## Canonical column order (exact)

1. `id`
2. `lemma`
3. `phonemic`
4. `phonetic`
5. `entry_type`
6. `pos`
7. `lexical_class_id`
8. `gloss`
9. `extended_gloss`
10. `definition`
11. `semantic_domain`
12. `register_id`
13. `status`
14. `root_id`
15. `stem_id`
16. `inflection_class_id`
17. `derivation_class_id`
18. `morphophonemic_class_id`
19. `animacy`
20. `gender`
21. `noun_class`
22. `person_class`
23. `transitivity`
24. `valency`
25. `argument_structure_type`
26. `origin_type`
27. `source_language_id`
28. `immediate_source_lexeme_id`
29. `ultimate_etymon_id`
30. `formation_type`
31. `component_lexeme_ids`
32. `usage_notes`
33. `translation_notes`
34. `notes`

## Column semantics (summary)

- IDs / references: `id`, `lexical_class_id`, `register_id`, `root_id`, `stem_id`, `inflection_class_id`, `derivation_class_id`, `morphophonemic_class_id`, `source_language_id`, `immediate_source_lexeme_id`, `ultimate_etymon_id`.
- Controlled categorical fields: `entry_type`, `pos`, `status`, `origin_type`, `formation_type`, `transitivity`, `valency`.
- Free text fields: `extended_gloss`, `definition`, `usage_notes`, `translation_notes`, `notes`.
- Mixed/basic descriptor fields: `lemma`, `phonemic`, `phonetic`, `gloss`, `semantic_domain`, `animacy`, `gender`, `noun_class`, `person_class`, `argument_structure_type`.

## List-like fields

- `component_lexeme_ids` stores one-or-more lexeme IDs using `|` as delimiter (e.g., `lex_root_a|lex_root_b`).
- Empty value means “not applicable / none known”.

## Missing values

- Represent missing/unknown values as empty cells.
- Avoid ad-hoc placeholders like `N/A` unless project-wide policy explicitly requires them.

## Canonical-table rule

`lexicon.csv` is the only canonical lexical table for a language/stage. Do not split lexical data into additional canonical CSV files.
