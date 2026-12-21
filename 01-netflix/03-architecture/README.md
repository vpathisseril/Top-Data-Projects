# End-to-end architecture | proposed
```mermaid
flowchart LR
 A[Synthetic event generator] --> B[JSONL landing volume]
 B --> C[Bronze raw Delta]
 C --> D[Silver canonical events]
 C --> E[Quarantine and retries]
 D --> F[Gold playback experience]
 D --> G[Gold pipeline operations]
 E --> G
 C --> G
 F --> H[Databricks SQL analytics]
 G --> H
 H --> I[Export synthetic aggregate snapshot]
 I --> J[Data Insight IQ themed Replit app]
```
Source file metadata: dataset_id, seed, manifest_count, schema_version. Bronze preserves original row/payload and ingestion metadata; Silver shared reusable canonical event data products. Gold tailored to the business or operational consumer. All layers record run ID and quality metrics. Batch first; later compare micro-batch/event streaming with same contracts and replay semantics. Delta/Unity Catalog are educational platform choices, not claims about Netflix's actual architecture. Use discrete table names and explicit full-refresh strategy first; later implement staging + MERGE and incremental checkpoint with event-time policy. Never expose restricted raw rows or workspace credentials to Replit.
