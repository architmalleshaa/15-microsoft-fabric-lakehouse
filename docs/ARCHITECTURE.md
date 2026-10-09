# Fabric Lakehouse Architecture

The deployment package defines a Fabric Lakehouse and ingestion notebook. The notebook reads a bounded Online Retail CSV from the Lakehouse `Files/landing` area, writes a raw Delta table, separates invalid rows into quarantine, derives revenue, removes business-key duplicates and merges valid rows into a silver Delta table. SQL queries and DAX measures cover country, customer, order, unit and revenue analysis.

Source-to-target reconciliation requires raw rows to equal valid plus quarantined rows. Credentials and workspace IDs are external environment or CLI configuration. Local tests cover structure, keys, measures and the reconciliation rule; an authenticated Fabric deployment is recorded separately.
