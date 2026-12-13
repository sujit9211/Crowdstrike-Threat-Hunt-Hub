# Query Documentation Standards

Every hunt should be understandable and safely reusable by an analyst who did not write it.

## Required metadata

| Field | Meaning |
|---|---|
| `title` | Human-readable hunt title |
| `platform` | Exact CrowdStrike product surface |
| `query_language` | Exact query language or syntax |
| `category` | Repository topic |
| `mitre` | Relevant ATT&CK technique IDs |
| `status` | `draft`, `reviewed`, `tested`, or `deprecated` |
| `author` | GitHub handle or team |
| `last_reviewed` | ISO date (`YYYY-MM-DD`) |

The index generator reads simple YAML-style front matter without requiring a YAML package. Keep metadata values simple; use one-line values and a YAML list for `mitre`.

## Query language clarity

Do not conflate Falcon LogScale CQL with Falcon console search or other query syntax. State the exact interface, language, required data, and any schema assumptions.

## Validation levels

- **Draft:** content is being authored.
- **Reviewed:** another analyst has reviewed clarity, scope, and safety.
- **Tested:** query was executed successfully; document test date and sanitized environment details.
- **Deprecated:** retained for reference but no longer recommended.

## Quality expectations

Include objective, required telemetry, query explanation, investigation pivots, expected results, false positives, limitations, ATT&CK mapping, validation notes, and references.

## Safety

Use synthetic examples. Never commit credentials, API tokens, customer identifiers, private IP inventories, raw logs, or details that could expose a production environment.
