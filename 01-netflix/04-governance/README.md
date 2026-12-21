# Governance & security design | proposed
| Asset | Owner role | Classification | Controls |
|---|---|---|---|
| Landing/manifest | Source engineering | Synthetic internal | Immutable source; check counts; verify schema |
| Bronze | Platform | Restricted in real deployment | Preserve originals, access control, lineage, retention |
| Silver | Data engineering | Restricted in real deployment | Quality rules, unique ID, provenance, quarantine review |
| Gold business | Product analytics | Aggregated | Metric definition and owner; consumer review |
| Gold operational | Data operations | Aggregated | Reconciliation, evidence and release status |

For a real service, pseudonymous viewing identifiers can still be sensitive; do not publish raw real IDs, tokens or logs. Document ownership, data dictionary, lineage, retention/erasure, region, encryption, permission reviews and schema change policy. Proposed controls are not claimed implemented. No access provisioning performed here. In this lab use your authorized personal workspace only. Review output for secrets, IP and confidential data before committing or deploying.
