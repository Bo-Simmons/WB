# Language Validation Tools

## What the starter validator checks

`validate_languages.py` currently validates each language/stage directory under `languages/data/` by checking:
- required files exist,
- `language.json` parses,
- required top-level keys are present in `language.json`,
- `lexicon.csv` exists and its header row exactly matches canonical order.

## How to run

From repository root:

```bash
python3 languages/tools/validate_languages.py
```

## Scope note

This is intentionally a starter validator. It focuses on structural integrity and format consistency, not full linguistic semantic validation.
