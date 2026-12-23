# CI/CD

![The four workflows and the runners they use](diagrams/04-ci-cd.png)

This is the plan. Today there is only `pr.yml`, and it runs yamllint and pytest. The rest arrives in phases 3 to 5.

## Two runners

GitHub's own runners can't reach my Splunk, so they get the work that doesn't need it: linting, validation, and unit tests against a throwaway Splunk container.

Anything that needs the real Splunk runs on a self-hosted runner: BOTSv3 tests, deployment, drift checks and reports. The repo is public, so those jobs must never run for pull requests from forks. Otherwise anyone could run code on that machine.

## Workflows

| Workflow | Runs | Does |
|---|---|---|
| `pr.yml` | On every pull request | Validates the rule, tests it on sample events, comments on the PR |
| `botsv3.yml` | By hand, before merging | Runs the rule on the full dataset and comments on the PR |
| `deploy.yml` | On push to `main` | Tests again, deploys, replays an attack and checks that the alert shows up |
| `hygiene.yml` | Daily | Checks for drift and missing data, then builds the report |

## Deploying and rolling back

A deploy makes the `dac_detections` app match the repo. To undo a bad rule, revert the commit and the next deploy restores the old version.

If someone edits a rule in the Splunk UI, the daily job reports it but doesn't overwrite it. It might have been an emergency fix, so a person should decide what to do with it.

## Credentials

The runner logs in with a token that can only manage the `dac_detections` app and search the indexes it needs. It never uses the admin password. The HEC token can only write to the `replay` index. Neither one is stored in the repo.
