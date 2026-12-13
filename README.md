**CrowdStrike Threat Hunt Hub**

A personal knowledge base for CrowdStrike Falcon threat hunting, detection engineering, and security investigations.

A curated collection of manually developed hunting queries, investigation techniques, detection research, MITRE ATT&CK mappings, and practical security references for the CrowdStrike Falcon platform.

This repository is independently maintained as a personal technical research and knowledge-sharing project.

---

What You'll Find Here

- Threat Hunting Queries – Practical queries for identifying suspicious activities, attacker techniques, and endpoint behaviour.
- Detection Engineering – Detection logic, investigation approaches, and ideas for improving security visibility.
- Investigation Playbooks – Structured approaches for analysing suspicious activity and validating potential threats.
- MITRE ATT&CK Mapping – Mapping hunting activities to adversary tactics and techniques.
- Security Research – Notes, references, and observations from vulnerability and threat research.

Hunting Categories

Category| Focus
Endpoint Hunting| Suspicious endpoint activity and execution
Process Execution| Process behaviour, command lines, and parent-child relationships
PowerShell| PowerShell abuse, suspicious scripts, and execution patterns
Network Hunting| Network connections and unusual communications
Persistence| Registry, services, scheduled tasks, and persistence mechanisms
Lateral Movement| Remote execution and movement across systems
Privilege Escalation| Suspicious privilege and account activity
Ransomware| Ransomware behaviour and related indicators
Webshell Detection| Web server abuse and suspicious webshell activity
Cloud Security| Cloud-related security activity
Threat Intelligence| IOC-driven hunting and threat context

Repository Navigation

Folder| Description
""CrowdStrike/"" (CrowdStrike/)| Hunting queries organised by category
""Documentation/"" (Documentation/)| Repository guidance and query documentation standards
""MITRE-ATTACK/"" (MITRE-ATTACK/)| MITRE ATT&CK references and mappings
""Playbooks/"" (Playbooks/)| Investigation and response playbooks
""Resources/"" (Resources/)| Supporting research and security references
""Wiki/"" (Wiki/)| Hunting methodology and platform documentation
""templates/"" (templates/)| Templates for documenting queries and playbooks
""scripts/"" (scripts/)| Repository validation and index-generation utilities

Getting Started

1. Browse the ""CrowdStrike"" (CrowdStrike/) directory.
2. Select a hunting category relevant to your investigation.
3. Review the query description, purpose, and usage notes.
4. Adapt the query to your Falcon environment and available telemetry.
5. Validate the results before using the query in an operational workflow.

Start with the "Getting Started documentation" (Documentation/GETTING-STARTED.md).

Query Documentation

Hunting queries should include enough context to make them understandable and reusable:

- Query name and objective
- Threat behaviour or activity being investigated
- Relevant MITRE ATT&CK technique, where applicable
- Query logic
- Expected results and investigation guidance
- Data requirements and limitations

See the "Query Documentation Standards" (Documentation/QUERY-STANDARDS.md).

Important Notes

- Queries are research and hunting references, not guaranteed detections.
- Query syntax and field availability may vary depending on Falcon modules, data sources, and environment configuration.
- Validate and test queries before operational use.
- Review potential false positives and tune queries to your environment.
- Use these materials only in systems and environments where you have appropriate authorization.

Read the full "Disclaimer" (DISCLAIMER.md).

About This Project

This is a personally maintained technical knowledge base. Content is added and refined through independent research, practical investigation experience, and testing.

The objective is to build a structured reference for threat hunters, detection engineers, and security professionals working with CrowdStrike Falcon.

Maintained independently. Not affiliated with or endorsed by CrowdStrike.
