# Requirements and acceptance criteria | proposed
| ID | Requirement | Acceptance test |
|---|---|---|
| R01 | Configurable synthetic data | Same seed/input yields same labeled dataset; 10k then 100k sessions |
| R02 | Bronze preservation | Manifest row count = Bronze rows; malformed payload preserved |
| R03 | Silver validation | Validate schema version, IDs, timestamps, event types and numeric domains; reject invalids |
| R04 | Idempotency | Canonical event ID uniqueness; duplicate and conflicting ID counts reported; replay gives same Gold outputs |
| R05 | Reconciliation | Bronze = accepted Silver + exact retries + quarantined rows using exclusive classification per run |
| R06 | Gold business metrics | Session starts by start day UTC/device/region; errors and completion rates with denominators; watch and buffering seconds reconcile |
| R07 | Quality monitoring | Per-run/per-layer counts, failure reason, freshness, duration, status; no missing metrics for executed stage |
| R08 | Failure recovery | Inject malformed input, duplicate, late and conflicting data; rerun without double counting |
| R09 | Consumer reporting | Dashboard values reconcile to exported Gold snapshot and mark synthetic provenance |
| R10 | Cost control | Runs within free workspace capacity or stop; no required model endpoint, paid APIs or hosting |
| R11 | Governance | Catalog + documented access, retention, lineage; no secrets/real PII in GitHub or public UI |

Release blockers: failed reconciliation, duplicate canonical IDs, missing required run metadata, unsuccessful required tests or unexplained metric differences. Initial thresholds are proposed; review after baseline. No production SLA claims.
