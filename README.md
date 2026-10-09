# Microsoft Fabric Retail Lakehouse

An independent portfolio project built with public or generated data to develop
hands-on skills. It is not employer work and contains no employer data.

**Status:** Fabric Lakehouse, notebook, SQL and semantic-model assets implemented and tested locally.

## Purpose

Implement a real Microsoft Fabric workspace using OneLake, a Lakehouse, ingestion, Delta tables and a small semantic model over the Online Retail dataset.

## Delivered

- Fabric CLI 1.7.0 and Azure CLI 2.91.0 setup receipt
- OneLake and Lakehouse ingestion workflow
- Delta tables and SQL endpoint queries
- Reconciled semantic model and small report
- Refresh or run evidence and limitations

## Evidence status

| Claim | Evidence level | Evidence |
|---|---|---|
| Microsoft Fabric | tested_local | deployable Lakehouse and notebook item package passes four local tests |
| OneLake | tested_local | landing and Delta table paths plus ownership boundaries documented |
| Fabric Lakehouse | tested_local | bronze, quarantine and silver Delta workflow with reconciliation implemented |
| semantic model | tested_local | five DAX measures and SQL analytical queries implemented |

Run `make validate` or `make evidence`. Authenticated deployment remains a separate `verified_live` step and does not block accurate implementation wording.

The Fabric CLI authenticated successfully on 2026-10-09, but the available Personal workspace returned `FeatureNotAvailable` when creating a Lakehouse. The redacted receipt is saved at `evidence/cloud_deployment_attempt.json`. A Fabric-enabled workspace or capacity is required for live execution.

## Delivery method

The project uses a prioritized backlog, sprint goals, acceptance criteria,
decision records and retrospectives. These document Agile practices for this
independent project; they do not imply employment on a Scrum team.
