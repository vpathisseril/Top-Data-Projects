# Step 1 — Workspace setup (safe inspection)
1. Open your Databricks Free Edition workspace. Navigate to Workspace > New > Git folder (menu labels may vary).
2. Clone https://github.com/vpathisseril/Top-Data-Projects.git with provider GitHub. If prompted, configure Git authorization through Databricks and GitHub. Use only the needed repository permissions; never paste credentials in chat or commit them.
3. Open the cloned 01-netflix folder. If Git folders are unavailable or quota restricted, download notebook source from GitHub and import into the workspace.
4. Create a Python notebook in your personal workspace and run the following read-only check using the available serverless compute:
```python
print("Spark version:", spark.version)
display(spark.sql("SELECT current_catalog() AS catalog, current_schema() AS schema"))
display(spark.sql("SHOW CATALOGS"))
```
5. Share the output (redact personal identifiers if shown) and confirm the repo folder is visible. Then identify a writable catalog/schema and create a dedicated project schema and volume only after deciding their names. No AI model inference is required.
6. Subsequent notebook sequence: 00_config, 01_landing_manifest, 02_bronze, 03_silver, 04_gold, 05_operational_quality, 06_validation_export. Outputs must include evidence, not only charts.
Official instructions: https://docs.databricks.com/aws/en/repos/git-operations-with-repos/ and https://docs.databricks.com/aws/en/getting-started/free-edition-limitations.
