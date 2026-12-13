<div align="center">

# CrowdStrike Threat Hunt Hub

**A practical collection of threat-hunting queries and investigation notes for CrowdStrike Falcon.**

[![Platform](https://img.shields.io/badge/Platform-CrowdStrike%20Falcon-E21E26?style=flat-square)](https://www.crowdstrike.com/)
[![Focus](https://img.shields.io/badge/Focus-Threat%20Hunting-243B53?style=flat-square)](https://attack.mitre.org/)
[![MITRE ATT%26CK](https://img.shields.io/badge/MITRE-ATT%26CK-6B4EFF?style=flat-square)](https://attack.mitre.org/)

[Browse Hunting Queries](CrowdStrike/) · [Documentation](Documentation/) · [Investigation Playbooks](Playbooks/) · [Wiki](https://github.com/sujit9211/Crowdstrike-Threat-Hunt-Hub/wiki)

</div>

---

## About

CrowdStrike Threat Hunt Hub is an independently maintained technical repository for documenting and organising threat-hunting content for the CrowdStrike Falcon platform.

It brings together practical hunting queries, investigation guidance, detection research, and supporting references in one place. The aim is to make hunts easier to discover, understand, adapt, and validate.

> This is a personal knowledge base and research project. It is not an official CrowdStrike project.

## Explore the repository

| Section | What it contains |
|---|---|
| **[Hunting Queries](CrowdStrike/)** | Queries organised by security use case and hunting category |
| **[Playbooks](Playbooks/)** | Investigation workflows and response guidance |
| **[MITRE ATT&CK](MITRE-ATTACK/)** | Technique references and ATT&CK mappings |
| **[Documentation](Documentation/)** | Getting started, repository structure, and query standards |
| **[Resources](Resources/)** | Supporting technical references and research |
| **[Templates](templates/)** | Reusable formats for documenting hunts and playbooks |
| **[Wiki](https://github.com/sujit9211/Crowdstrike-Threat-Hunt-Hub/wiki)** | Hunting methodology and platform notes |

## Hunting coverage

Queries are grouped into the following areas:

| Area | Hunting focus |
|---|---|
| Endpoint | Suspicious endpoint activity and behavioural indicators |
| Process execution | Process chains, command lines, and unusual execution |
| PowerShell | Script execution and potentially suspicious PowerShell activity |
| Network | Network connections and unusual communication patterns |
| Persistence | Services, scheduled tasks, registry changes, and other persistence methods |
| Lateral movement | Remote access and movement between systems |
| Privilege escalation | Unexpected privilege changes and elevation behaviour |
| Ransomware | Behaviours commonly associated with ransomware activity |
| Webshells | Suspicious web-server processes and webshell-related activity |
| Cloud | Cloud-related activity and security investigations |
| Threat intelligence | IOC-based hunting and threat-context enrichment |

## Using a query

1. Open **[CrowdStrike/](CrowdStrike/)** and choose a relevant category.
2. Read the hunt description, objective, and data requirements.
3. Review the query and adapt it to your Falcon environment.
4. Run it within an authorised environment and investigate the results.
5. Tune the logic based on telemetry availability and expected false positives.

Start with the [Getting Started guide](Documentation/GETTING-STARTED.md) and follow the [Query Documentation Standards](Documentation/QUERY-STANDARDS.md).

## Query quality and validation

A query is most useful when its purpose and limitations are clear. Where applicable, entries should document:

- **Objective** — what behaviour or activity the hunt is intended to identify.
- **Logic** — the query and relevant fields.
- **ATT&CK mapping** — associated tactics and techniques, where known.
- **Data requirements** — telemetry or Falcon capabilities needed.
- **Triage guidance** — how to interpret and investigate matches.
- **Limitations** — tuning considerations, gaps, and likely false positives.

## Important

- These queries are hunting starting points, not guaranteed detections.
- Syntax, field names, and data availability can vary by Falcon product, configuration, and environment.
- Validate every query before operational use; test and tune it for your environment.
- Review results in context. A query match is not, by itself, proof of malicious activity.
- Use the content only on systems and environments where you have permission.

## Maintainer

Maintained as an independent personal research and knowledge-sharing project.

**Not affiliated with, sponsored by, or endorsed by CrowdStrike.**

---

<div align="center">

*Research. Hunt. Validate. Improve.*

</div>
