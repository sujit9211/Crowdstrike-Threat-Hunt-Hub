# Contributing

Thank you for helping improve the CrowdStrike Threat Hunt Hub.

## Before submitting

- Confirm you are authorized to share the content.
- Remove customer identifiers, internal infrastructure details, credentials, tokens, and sensitive incident data.
- Identify the exact CrowdStrike product surface and query language.
- Include the required telemetry and any prerequisites.
- Explain what the hunt is intended to find and what it cannot prove.
- Test queries before marking them `tested`.
- Prefer small, focused pull requests.

## Add a new hunt

1. Choose the closest folder under `CrowdStrike/`.
2. Copy `templates/HUNT-TEMPLATE.md`.
3. Add YAML front matter using the documented fields.
4. Include query syntax in a fenced code block.
5. Run:

   ```bash
   python scripts/build_indexes.py
   python scripts/validate_repo.py
   ```

6. Open a pull request and describe validation performed.

## Review checklist

- [ ] Query language and product surface are identified.
- [ ] Required event sources and fields are documented.
- [ ] Query is formatted in a code fence and is copyable.
- [ ] MITRE ATT&CK mapping is relevant and not overstated.
- [ ] Expected results and false positives are explained.
- [ ] No sensitive or customer-specific information is present.
- [ ] Status accurately reflects review and testing.
- [ ] Links and generated indexes are updated.

## Naming

Use descriptive filenames in kebab-case, such as `suspicious-powershell-download.md`. Avoid generic names such as `query1.md`.

## Pull requests

Do not submit large collections of unreviewed AI-generated queries. Human review and environment-specific validation are required.
