# Translation Policy (Template Starter)

## Default register
- Default output register ID: `reg_default`.
- Switch register only with explicit contextual evidence or user direction.

## Handling unknown words
- Preferred fallback order: descriptive paraphrase -> controlled borrowing -> flagged unknown token.

## Proper names
- Preserve source orthography unless transliteration policy requires conversion.
- Document name inflection behavior explicitly when applicable.

## Borrowings vs calques
- Use calques for transparent compositional terms when natural.
- Use borrowings for technical terms or when calque harms clarity.

## Ambiguity resolution
- Prioritize discourse context and argument structure cues.
- If unresolved, emit conservative translation and mark ambiguity in notes.

## Article/definiteness handling
- Apply target-language definiteness rules, not direct word-by-word article transfer.

## Argument omission
- Permit omission only when recoverable and grammatical in target register.

## Idiomaticity
- Prefer idiomatic equivalents over literal mapping unless literalness is requested.

## Culturally specific terms
- Prefer gloss + short note when no close equivalent exists.

## Categories language forces but English may not
- Placeholder examples: evidentiality, honorific/register marking, switch-reference.

## Categories English forces but language may ignore
- Placeholder examples: overt article distinctions, rigid tense contrasts.
