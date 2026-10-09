# Evidence Ledger: Microsoft Fabric Retail Lakehouse

Implementation and local tests are recorded independently from authenticated Fabric deployment.

| Claim | Implementation | Test or run evidence | Measured result | Status |
|---|---|---|---|---|
| Microsoft_Fabric | Fabric item package and deployment config | four local asset tests | Fabric CLI 1.7.0, Azure CLI 2.91.0 | tested_local |
| OneLake | landing and table paths in notebook | architecture review test | Files/landing to managed Delta tables | tested_local |
| Fabric_Lakehouse | bronze/quarantine/silver notebook | reconciliation and merge tests | raw = valid + quarantine encoded | tested_local |
| semantic_model | DAX measures and SQL queries | safe-division test | five DAX measures | tested_local |

## Review log

- 2026-10-08: Project scaffold created.
- 2026-10-09: Fabric CLI authentication verified; Lakehouse creation was blocked by `FeatureNotAvailable` in the only available Personal workspace. See `cloud_deployment_attempt.json`.
- 2026-10-08: Fabric deployment package, notebook, SQL and DAX assets passed four local tests; no live workspace claim recorded.
