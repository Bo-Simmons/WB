#!/usr/bin/env python3
"""Starter validator for the languages subsystem.

Checks each language directory under languages/data/ for required files,
JSON parseability, required top-level keys, and exact lexicon CSV headers.
"""

from __future__ import annotations

import csv
import json
import sys
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[2]
DATA_DIR = REPO_ROOT / "languages" / "data"

REQUIRED_FILES = [
    "language.json",
    "lexicon.csv",
    "docs/grammar_notes.md",
    "docs/open_questions.md",
    "docs/examples.md",
    "docs/translation_policy.md",
]

REQUIRED_TOP_LEVEL_KEYS = [
    "metadata",
    "phonology",
    "morphology",
    "syntax",
    "semantics_pragmatics",
    "sociolinguistics",
    "diachrony",
    "translation",
]

EXPECTED_LEXICON_HEADER = [
    "id",
    "lemma",
    "phonemic",
    "phonetic",
    "entry_type",
    "pos",
    "lexical_class_id",
    "gloss",
    "extended_gloss",
    "definition",
    "semantic_domain",
    "register_id",
    "status",
    "root_id",
    "stem_id",
    "inflection_class_id",
    "derivation_class_id",
    "morphophonemic_class_id",
    "animacy",
    "gender",
    "noun_class",
    "person_class",
    "transitivity",
    "valency",
    "argument_structure_type",
    "origin_type",
    "source_language_id",
    "immediate_source_lexeme_id",
    "ultimate_etymon_id",
    "formation_type",
    "component_lexeme_ids",
    "usage_notes",
    "translation_notes",
    "notes",
]


def find_language_dirs(data_dir: Path) -> list[Path]:
    """Return immediate child directories under languages/data/ as language dirs."""
    if not data_dir.exists():
        return []
    return sorted([p for p in data_dir.iterdir() if p.is_dir()])


def validate_required_files(lang_dir: Path) -> list[str]:
    errors: list[str] = []
    for rel in REQUIRED_FILES:
        path = lang_dir / rel
        if not path.exists():
            errors.append(f"Missing required file: {path}")
    return errors


def validate_language_json(lang_dir: Path) -> tuple[list[str], dict | None]:
    errors: list[str] = []
    language_json_path = lang_dir / "language.json"
    if not language_json_path.exists():
        return errors, None

    try:
        with language_json_path.open("r", encoding="utf-8") as f:
            data = json.load(f)
    except json.JSONDecodeError as exc:
        errors.append(f"Invalid JSON in {language_json_path}: {exc}")
        return errors, None

    if not isinstance(data, dict):
        errors.append(f"Top-level JSON must be an object: {language_json_path}")
        return errors, None

    for key in REQUIRED_TOP_LEVEL_KEYS:
        if key not in data:
            errors.append(f"Missing top-level key '{key}' in {language_json_path}")

    return errors, data


def validate_lexicon_csv(lang_dir: Path) -> list[str]:
    errors: list[str] = []
    lexicon_path = lang_dir / "lexicon.csv"
    if not lexicon_path.exists():
        return errors

    try:
        with lexicon_path.open("r", encoding="utf-8", newline="") as f:
            reader = csv.reader(f)
            header = next(reader, None)
    except OSError as exc:
        errors.append(f"Unable to read {lexicon_path}: {exc}")
        return errors

    if header is None:
        errors.append(f"Empty CSV file (missing header): {lexicon_path}")
        return errors

    if header != EXPECTED_LEXICON_HEADER:
        errors.append(
            "Header mismatch in "
            f"{lexicon_path}.\nExpected: {EXPECTED_LEXICON_HEADER}\nFound:    {header}"
        )

    return errors


def main() -> int:
    all_errors: list[str] = []

    language_dirs = find_language_dirs(DATA_DIR)
    if not language_dirs:
        all_errors.append(f"No language directories found under {DATA_DIR}")

    for lang_dir in language_dirs:
        all_errors.extend(validate_required_files(lang_dir))
        json_errors, _data = validate_language_json(lang_dir)
        all_errors.extend(json_errors)
        all_errors.extend(validate_lexicon_csv(lang_dir))

    if all_errors:
        print("Validation failed with the following errors:")
        for err in all_errors:
            print(f"- {err}")
        return 1

    print("Validation succeeded: all language directories passed starter checks.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
