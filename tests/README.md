# Rule tests

![Six test layers and the rule statuses](../docs/diagrams/05-test-strategy.png)

These tests check the rules. Tests for the `dac` tool are in `unit_tests/`.

The cheap tests come first. A rule has to pass the first five before it goes to production.

1. Static: the YAML, schema, ATT&CK ID and ADS headings are valid.
2. Unit: the search finds the attack samples and ignores the harmless ones.
3. BOTSv3: the rule finds every expected attack in the full dataset.
4. Noise: the number of other results stays under the limit in `test.yml`.
5. Integration: the deployed rule raises an alert when an attack is replayed.
6. Evasion: what happens with known ways around the rule. This one doesn't block a merge. Gaps are written down in the rule's ADS document.

When the BOTSv3 test misses an attack, the report should say why. Either the event or its fields aren't in the index, or they are and the rule didn't match. Those are different problems with different fixes.

A rule starts as `experimental`, then moves to `staging`, `production` and eventually `deprecated`. Moving to production is its own pull request that only changes `dac.stage`.

## Files

```text
tests/<platform>/<rule>/
├── test.yml          # time range, expected attacks, false positive limit
├── tp_botsv3.json    # events the rule must catch
├── fp_botsv3.json    # similar events it must ignore
└── evasion.json      # ways around the rule (synthetic)
```

Start from [templates/test.yml](../templates/test.yml). Events from a real AWS account have to be sanitized first.
