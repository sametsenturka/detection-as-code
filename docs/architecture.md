# Architecture

This page follows a log event from its source to an alert. It describes the planned design; the [README](../README.md) says what is built so far. Dashed lines in the diagrams are optional extensions (G1 to G6).

![Data sources on the left, Splunk in the middle, outputs on the right, code underneath](diagrams/00-overview.png)

The code never sits in the path of the data. It talks to Splunk from outside, over the REST API. When an alert turns out to be a false positive, the fix goes back in as a pull request.

## Data sources

![Data sources flowing into Splunk indexes](diagrams/01-data-sources.png)

The core uses two sources, both taken from BOTSv3.

The dataset itself is from 2018 and never changes. Tests always run on the same events, so results from different days can be compared.

The catch is that scheduled rules look at the last five minutes, and 2018 data never falls in that window. So a small container replays normal BOTSv3 events with today's timestamps. [replay/](../replay/README.md) explains how.

G1, G2 and G6 would add real sources later ([extensions/](../extensions/README.md)). Each source gets its own index, which makes it easy to tell where a result came from.

| Index | Contents | Written by |
|---|---|---|
| `botsv3` | The BOTSv3 dataset | Nobody, it comes pre-indexed |
| `replay` | Replayed normal events and attacks sent by hand | `dac replay`, over HEC |
| `dac_alerts` | Rule results | The rules, with `collect` |
| `lab_windows` (G1) | Sysmon and Event Log from the VM | Universal Forwarder |
| `lab_aws` (G2) | CloudTrail from the lab account | Splunk Add-on for AWS |
| `aws_app` (G6) | CloudTrail from the e-commerce account | Splunk Add-on for AWS |

## Inside Splunk

![Indexes, macros, rules and alerts inside Splunk](diagrams/02-splunk-internals.png)

A rule never says `index=botsv3`. It uses a macro such as `` `dac_cloudtrail` ``, and the macro lists the indexes. Adding a source later means changing the macro and leaving the rules alone.

Everything deployed from this repo goes into one app, `dac_detections`: the rules as saved searches, a `_filter` macro for each rule, and the allowlists.

This setup doesn't have Enterprise Security, so there are no notable events. Rules write their results to the `dac_alerts` index instead. The verdict for each alert (`tp`, `fp` or `benign`) is kept in the `dac_triage` lookup.

The same rule runs in two situations:

| | In tests | Live |
|---|---|---|
| When | On a pull request or deploy | Every five minutes |
| Data | `botsv3`, fixed time range | `replay` and any extension indexes, last five minutes |
| What it tells me | Whether the rule finds what it should | Whether it works on a live stream, and how noisy it is |

The search doesn't change between the two, only the index and the time range. If a rule passes its tests but finds nothing live, field names, sourcetypes and timestamps are the first things to check.

## The life of a rule

![Eight steps from writing a rule to triaging its alerts](diagrams/06-rule-journey.png)

Blue steps happen in Git and CI, gray ones in Splunk.

If triage finds a false positive, the first thing to change is the allowlist or the rule's `_filter` macro, not the search itself. That change goes through the same tests as a new rule, so an allowlist entry that hides a known attack fails the build.

All the diagrams are listed in [docs/diagrams/](diagrams/README.md).
