# Reports and coverage

![Report inputs, dac report, Navigator layer and dashboard](../docs/diagrams/09-outputs-reporting.png)

Planned for phase 7. `dac report` will write its output to this folder. The dashboard JSON goes in `dashboards/`.

A technique counts as covered only if its rule has passed a test. Colors in the ATT&CK Navigator layer:

| Color | Meaning |
|---|---|
| Green | Tested with a real attack from BOTSv3 |
| Blue | Tested with `attack_data` or a synthetic event |
| Yellow | There is a rule, but it hasn't been tested |
| Gray | No rule |

For each rule, the dashboard also shows the number of alerts, the false positive rate, alerts waiting for triage, false positives before and after tuning, and known gaps.
