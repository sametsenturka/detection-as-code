# Diagrams

All the diagrams are pages in one file, `dac-diagrams.drawio`. The PNGs are exports of those pages.

| File | Shows | Explained in |
|---|---|---|
| [00](00-overview.png) | Overview | [Architecture](../architecture.md) |
| [01](01-data-sources.png) | Data sources and indexes | [Architecture](../architecture.md#data-sources) |
| [02](02-splunk-internals.png) | Inside Splunk | [Architecture](../architecture.md#inside-splunk) |
| [03](03-repo-and-cli.png) | Repo folders and `dac` commands | [dac](../../dac/README.md) |
| [04](04-ci-cd.png) | Workflows | [CI/CD](../ci_cd.md) |
| [05](05-test-strategy.png) | Test layers and rule statuses | [tests](../../tests/README.md) |
| [06](06-rule-journey.png) | The life of a rule | [Architecture](../architecture.md#the-life-of-a-rule) |
| [07](07-live-replay-triage.png) | Replay, alerts, triage | [replay](../../replay/README.md) |
| [08](08-aws-deployment.png) | AWS setup | [infra](../../infra/README.md) |
| [09](09-outputs-reporting.png) | Reports and coverage | [reports](../../reports/README.md) |
| [10](10-g1-windows-lab.png) | G1 | [extensions](../../extensions/README.md#g1-windows-attacks-in-a-vm) |
| [11](11-g2-g6-cloudtrail.png) | G2 and G6 | [extensions](../../extensions/README.md#g2-and-g6-cloudtrail-from-real-accounts) |
| [12](12-g3-staging-production.png) | G3 | [extensions](../../extensions/README.md#g3-staging-and-production) |
| [13](13-g4-soar-response.png) | G4 | [extensions](../../extensions/README.md#g4-automated-response) |

To change one, open the `.drawio` file in [app.diagrams.net](https://app.diagrams.net), edit the page, and export it as a PNG at 200% zoom under the same file name. Commit both files together so they stay in sync.

The repo is public, so keep account IDs, instance IDs, ARNs and IP addresses out of the diagrams.
