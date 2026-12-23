# dac

![Repo folders, dac commands and their targets](../docs/diagrams/03-repo-and-cli.png)

`dac` is the command-line tool that both CI runners use. The workflow files only decide which commands run and in what order.

None of the commands are written yet. Until one is, it exits with code 2, so an empty command can't pass in CI.

| Command | Does | Phase |
|---|---|---|
| `dac validate` | Checks the rule schema, ATT&CK ID and ADS headings | 3 |
| `dac convert` | Converts Sigma rules to SPL | 3 |
| `dac fixtures` | Exports BOTSv3 events as test data | 3 |
| `dac test` | Runs the rule tests: unit, evasion, botsv3, integration | 4 |
| `dac deploy` | Writes the rules in the repo to Splunk | 5 |
| `dac drift` | Reports differences between Splunk and the repo | 5 |
| `dac replay` | Sends events to the `replay` index over HEC | 7 |
| `dac triage` | Marks an alert as `tp`, `fp` or `benign` | 7 |
| `dac report` | Builds the coverage report and Navigator layer | 7 |

Tests for the tool itself are in [unit_tests/](../unit_tests/).
