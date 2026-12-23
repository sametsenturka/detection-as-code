# Hybrid Detection-as-Code

Six Splunk detections for Windows and AWS, managed like code. Rules live in this repo, go through a pull request, get tested against data, and are deployed to Splunk by a script. Nobody edits them in the Splunk UI. The test data is Splunk's public BOTSv3 dataset.

This is still a skeleton. No rules are written yet, and the `dac` commands exist but don't do anything.

## Architecture

![Data sources on the left, Splunk in the middle, outputs on the right, code underneath](docs/diagrams/00-overview.png)

Logs come in from the left, the rules run inside Splunk, and alerts and reports come out on the right. The code at the bottom deploys the rules and runs the tests. Dashed boxes are extensions I may add after the core works. The diagrams show the planned design, so not everything in them exists yet.

[docs/architecture.md](docs/architecture.md) goes through the parts in more detail, and the rest of the diagrams are [further down this page](#diagrams).

## Rules

| # | File | ATT&CK | Status |
|---|---|---|---|
| W1 | `windows/suspicious_powershell_encoded_command` | T1059.001 | To do |
| W2 | `windows/lsass_access_suspicious_mask` | T1003.001 | To do |
| W3 | `windows/windows_new_service_installed` | T1543.003 | To do |
| A1 | `cloud/aws_iam_access_key_created_for_other_user` | T1098.001 | To do |
| A2 | `cloud/aws_s3_bucket_exposed` | T1530 | To do |
| A3 | `cloud/aws_cloudtrail_logging_disabled` | T1562.008 | To do |

The Windows rules come first. AWS starts once those three work from pull request to alert.

## Setup

```bash
python -m venv .venv
source .venv/bin/activate      # Windows PowerShell: .venv\Scripts\Activate.ps1
pip install -e ".[dev]"
dac --help
pytest
```

Splunk itself is covered in [infra/](infra/README.md).

## Folders

| Folder | What's in it |
|---|---|
| `detections/` | Rules in the security_content YAML format, by platform |
| `sigma/` | Sigma source for the rules that have one |
| `macros/` | Index macros and one `_filter` macro per rule |
| `lookups/` | Allowlists, with who added each entry, why, and until when |
| [`tests/`](tests/README.md) | `test.yml` and sample events for each rule |
| [`replay/`](replay/README.md) | Events that get replayed into Splunk |
| `docs/` | ADS documents, decision records, architecture |
| [`dac/`](dac/README.md) | The Python CLI |
| `unit_tests/` | Tests for the CLI itself |
| [`infra/`](infra/README.md) | Splunk setup |
| [`extensions/`](extensions/README.md) | Optional work, G1 to G6 |
| `dashboards/`, [`reports/`](reports/README.md) | Dashboard JSON and generated reports |

## Adding a rule

Copy these three templates, using the same rule name for each, and open a pull request from a new branch.

| Template | Copy to |
|---|---|
| `templates/detection.yml` | `detections/<platform>/<rule>.yml` |
| `templates/test.yml` | `tests/<platform>/<rule>/test.yml` |
| `templates/ads.md` | `docs/ADS/<rule>.md` |

Don't commit passwords, tokens or real account data. Local values go in `.env` (see `.env.example`). Events from a real AWS account have to be sanitized before they can be used as test data.

## CI

Right now `pr.yml` runs yamllint and pytest on pull requests and on pushes to `main`. Rule validation, BOTSv3 tests and deployment are planned in [docs/ci_cd.md](docs/ci_cd.md).

## Diagrams

The editable source is in [docs/diagrams/](docs/diagrams/README.md).

### Data sources

Where the logs come from and which index they end up in. [More](docs/architecture.md#data-sources)

![Data sources flowing into Splunk indexes](docs/diagrams/01-data-sources.png)

### Inside Splunk

Rules read from macros instead of naming an index, and write their results to `dac_alerts`. [More](docs/architecture.md#inside-splunk)

![Indexes, macros, rules and alerts inside Splunk](docs/diagrams/02-splunk-internals.png)

### Repository and CLI

What each `dac` command reads and what it changes. [More](dac/README.md)

![Repo folders, dac commands and their targets](docs/diagrams/03-repo-and-cli.png)

### CI/CD

Four workflows on two runners. Only `pr.yml` exists today. [More](docs/ci_cd.md)

![The four workflows and the runners they use](docs/diagrams/04-ci-cd.png)

### Tests

The checks a rule has to pass before it goes to production. [More](tests/README.md)

![Six test layers and the rule statuses](docs/diagrams/05-test-strategy.png)

### The life of a rule

From the first draft to triage, and back again if it turns out to be noisy. [More](docs/architecture.md#the-life-of-a-rule)

![Eight steps from writing a rule to triaging its alerts](docs/diagrams/06-rule-journey.png)

### Live events and triage

Normal events are replayed all day. Attacks are only sent by hand. [More](replay/README.md)

![Replay, scheduled rules, alerts and triage](docs/diagrams/07-live-replay-triage.png)

### AWS setup

Splunk runs on EC2 with no inbound ports, so access goes through Session Manager. The replay container and the runner aren't set up yet. [More](infra/README.md)

![AWS setup and access to Splunk](docs/diagrams/08-aws-deployment.png)

### Reports and coverage

What goes into the coverage report and what comes out. [More](reports/README.md)

![Report inputs, dac report, Navigator layer and dashboard](docs/diagrams/09-outputs-reporting.png)

### G1: Windows attacks in a VM

Atomic Red Team runs an attack in a VM and the same Windows rules have to catch it. [More](extensions/README.md#g1-windows-attacks-in-a-vm)

![Atomic Red Team, Sysmon and Splunk](docs/diagrams/10-g1-windows-lab.png)

### G2 and G6: CloudTrail from real accounts

One empty account for attacks, and one real account that only supplies normal activity. [More](extensions/README.md#g2-and-g6-cloudtrail-from-real-accounts)

![CloudTrail from two AWS accounts into Splunk](docs/diagrams/11-g2-g6-cloudtrail.png)

### G3: staging and production

A second Splunk, with a manual approval before anything reaches production. [More](extensions/README.md#g3-staging-and-production)

![Staging, approval and production](docs/diagrams/12-g3-staging-production.png)

### G4: automated response

When A1 fires in the lab account, the new access key gets disabled. [More](extensions/README.md#g4-automated-response)

![From an A1 alert to a disabled access key](docs/diagrams/13-g4-soar-response.png)
