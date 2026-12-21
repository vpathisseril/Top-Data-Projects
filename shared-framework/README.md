# Repeatable delivery framework

| Gate | Accountable role (proposed) | Evidence to advance |
|---|---|---|
| G1 Discovery | Head of Data | Business context, use cases, requirements, scope, stakeholders |
| G2 Architecture & governance | Chief architect | ADR, data contracts, privacy/security review, lineage, cost plan |
| G3 Source readiness | Source engineering lead | Data dictionary, synthetic source manifest, counts, schema version |
| G4 Bronze | Data engineering lead | Source-to-landed reconciliation, parsing quality, replay evidence |
| G5 Silver | Data engineering lead | Unique keys, validation/quarantine, duplicate and late-event metrics |
| G6 Gold | Domain product owner | Metric reconciliation, definitions, consumer signoff |
| G7 Operational readiness | SRE / quality lead | Run history, alerts, runbook, replay, failure recovery |
| G8 Consumer acceptance | Product/analytics lead | Dashboard accuracy, accessible app, evidence from exported snapshot |
| G9 Publication | Head of Data | Reviewed repo, validated claims, no secrets or proprietary content |

Leadership showcase: establish a product-aligned team, delegate ownership, define decision rights and controls, communicate trade-offs, maintain a risk register, hold outcome-based reviews, and coach engineers through code review. Roles are a proposed operating model, not actual personnel. Build a weekly executive scorecard covering delivery status, reliability, quality, SLAs, risks, cost/quota and business outcomes.
