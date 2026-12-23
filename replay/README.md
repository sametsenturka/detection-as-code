# Replay and triage

![Replay, scheduled rules, alerts and triage](../docs/diagrams/07-live-replay-triage.png)

Planned for phase 7.

The scheduled rules only look at the last five minutes, and BOTSv3 is from 2018. Replay takes events from the dataset, shifts their timestamps to now, and sends them to Splunk.

| File | Command | Sends |
|---|---|---|
| `background_pool.yml` | `dac replay --continuous` | Normal events only, 50 to 100 a minute, all day |
| `attacks.yml` | `dac replay --attack W1` | One known attack, when I ask for it |

Attacks stay out of the background stream on purpose. If they were in it, the rules would raise the same alerts on every loop and I couldn't measure noise. This way, an alert on background events is probably a false positive, and an alert after `--attack` is expected. The `source` field tells them apart: `dac:replay:background` or `dac:replay:attack`.

The timestamp sent to HEC and the one inside the raw event have to move together, or the fields will contradict each other.

At this rate the stream should use about 70 to 150 MB a day. Splunk Free allows 500 MB. That's an estimate based on 1 KB per event, and Sysmon events can be bigger, so the real volume needs measuring.

## Triage

Alerts land in `dac_alerts`. To record a verdict:

```bash
dac triage <alert_id> --verdict fp --note "software deployment script"
```

The verdict can be `tp`, `fp` or `benign`. A false positive leads to a pull request that changes the allowlist or the `_filter` macro and mentions the `alert_id`. CI then checks that the known attacks are still caught.

A replayed stream repeats itself. It won't show new software, new users or changing habits. G6 is meant to cover that with real data.
