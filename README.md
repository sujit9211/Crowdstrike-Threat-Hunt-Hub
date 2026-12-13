# CrowdStrike Threat Hunt Hub

A community-driven knowledge base for hunting, investigation, and detection engineering with CrowdStrike Falcon.

> **Scope:** This repository provides documentation structure and a place to publish manually authored hunting content. It does not contain automatically generated or vendor-certified detections. Validate every query against your Falcon environment, data sources, permissions, and current product documentation before use.

## What you'll find

- **Hunting content:** manually maintained queries and hunt notes organized by topic.
- **Platform guidance:** separate notes for Falcon LogScale / CQL and Falcon console search capabilities.
- **Investigation playbooks:** repeatable workflows for triage and investigation.
- **MITRE ATT&CK mapping:** technique references to help organize hunts.
- **Contributor guidance:** a consistent format for adding and reviewing content.

## Repository map

| Path | Purpose |
|---|---|
| [`CrowdStrike/`](CrowdStrike/) | Hunting content organized by topic |
| [`Documentation/`](Documentation/) | Platform notes, methodology, and operating guidance |
| [`MITRE-ATTACK/`](MITRE-ATTACK/) | ATT&CK mapping and coverage notes |
| [`Playbooks/`](Playbooks/) | Investigation playbooks |
| [`Resources/`](Resources/) | External references and learning resources |
| [`Wiki/`](Wiki/) | Pages ready to publish to the GitHub Wiki |
| [`scripts/`](scripts/) | Local tools to build and validate indexes |

## Quick start

1. Browse the topic folders under [`CrowdStrike/`](CrowdStrike/).
2. Copy [`templates/HUNT-TEMPLATE.md`](templates/HUNT-TEMPLATE.md) for a new hunt.
3. Add your query and document the required telemetry, time range, rationale, expected results, false positives, and response guidance.
4. Run the index builder:

   ```bash
   python scripts/build_indexes.py
   ```

5. Validate links and required metadata:

   ```bash
   python scripts/validate_repo.py
   ```

6. Commit and push your changes.

## Add a hunt

Create a Markdown file in the most relevant topic folder, for example:

`CrowdStrike/Process-Execution/Suspicious-PowerShell-Execution.md`

Use the template and include a YAML metadata block:

```yaml
---
title: Suspicious PowerShell Execution
platform: Falcon LogScale
query_language: CQL
category: Process Execution
mitre:
  - T1059.001
status: draft
author: Your GitHub handle
last_reviewed: 2026-12-13
---
```

The query itself should be included in a fenced code block. Never publish customer data, real hostnames, usernames, internal IP ranges, API tokens, credentials, or proprietary incident details.

## Query language and platform notes

Keep query syntax clearly labeled. **Falcon LogScale CQL and Falcon console search / Advanced Event Search are not interchangeable query languages.** Document the exact product surface and syntax used, and link to current CrowdStrike documentation where possible. Do not label a query as tested unless it has actually been tested and the test context is recorded.

## Contribution and review

See [`CONTRIBUTING.md`](CONTRIBUTING.md) and [`Documentation/QUERY-STANDARDS.md`](Documentation/QUERY-STANDARDS.md). Suggested review states:

- `draft` — authored, not yet validated.
- `reviewed` — peer-reviewed for clarity and safety.
- `tested` — executed successfully in a stated environment and time.
- `deprecated` — retained for history but no longer recommended.

## GitHub Wiki

The [`Wiki/`](Wiki/) directory contains source Markdown pages. GitHub's Wiki is a separate Git repository. Follow [`Documentation/GITHUB-PUBLISHING.md`](Documentation/GITHUB-PUBLISHING.md) to publish these pages.

## License and disclaimer

Unless stated otherwise, this project is released under the MIT License. Product names are used for identification only. This project is independent and is not affiliated with, endorsed by, or sponsored by CrowdStrike. Use content only on systems you are authorized to monitor and investigate. See [`DISCLAIMER.md`](DISCLAIMER.md).
