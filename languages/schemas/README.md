# Schemas and Specs

This directory contains machine-readable and human-readable format definitions for the language subsystem.

## What is formally validated now
- `language.schema.json` provides starter structural validation for `language.json`.
- The validator checks required top-level sections and basic parse integrity.
- The validator also checks `lexicon.csv` exact header order.

## What is documented but not fully enforced yet
- Deep semantic relationships (e.g., every ID reference resolving).
- Full morphological/syntactic consistency constraints.
- Exhaustive object-level restrictions for all optional substructures.

## Practical schema philosophy
The schema is intentionally practical and permissive for iteration. It enforces obvious core structure while leaving room for evolving linguistic analysis.
