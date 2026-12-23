# Extensions

Optional work for after the core is done. They can be added in any order. None of them exist yet.

| # | What | Why |
|---|---|---|
| G1 | [Windows attacks in a VM](#g1-windows-attacks-in-a-vm) | Test the Windows rules on real attack logs |
| G2 | [AWS attacks in a lab account](#g2-and-g6-cloudtrail-from-real-accounts) | Test the AWS rules on real CloudTrail |
| G3 | [Staging and production](#g3-staging-and-production) | Try a rule somewhere safe first |
| G4 | [Automated response](#g4-automated-response) | Act on an alert without waiting for a person |
| G5 | Pull request reviews from a mentor | Get a second opinion on the rules |
| G6 | [CloudTrail from an e-commerce app](#g2-and-g6-cloudtrail-from-real-accounts) | See how noisy the AWS rules are on real activity |

## G1: Windows attacks in a VM

![Atomic Red Team, Sysmon and Splunk](../docs/diagrams/10-g1-windows-lab.png)

Atomic Red Team runs the attack in a VM. Sysmon and the Windows Event Log record it, and the Universal Forwarder sends the logs to Splunk. Rules W1 to W3 stay the same. Only the `` `dac_sysmon` `` macro changes, to include `lab_windows`.

Run the tests in the VM only, never on a personal computer, and clean up or restore the snapshot after each one. If Defender blocks a test, record it as `blocked_by_av`, not as detected.

Splunk accepts no inbound connections, so the diagram sends port 9997 through an SSM tunnel. I haven't tried that yet.

## G2 and G6: CloudTrail from real accounts

![CloudTrail from two AWS accounts into Splunk](../docs/diagrams/11-g2-g6-cloudtrail.png)

Both accounts are connected the same way. CloudTrail writes to an S3 bucket, S3 puts a message on an SQS queue, and the Splunk Add-on for AWS polls the queue and downloads the file. Splunk opens the connection, so no inbound port is needed.

G2 is a separate, empty account where Stratus Red Team runs attacks. Set up the budget alarm before anything else. After each test, run `stratus cleanup` and check `stratus status` for leftovers.

G6 is the account behind a real e-commerce app. It only provides normal activity, and attacks are never run there. Its logs contain real account IDs, IP addresses and user names, so nothing from it goes into this repo without being sanitized.

In both accounts, Splunk's IAM identity can read that one queue and that one bucket and nothing else.

## G3: staging and production

![Staging, approval and production](../docs/diagrams/12-g3-staging-production.png)

This adds a second Splunk container. A rule goes to staging first and has to pass the integration test there. Someone then approves the production deploy through a GitHub Environment.

Rules marked `staging` only go to staging. Rules marked `production` go to both. Both containers get the same data, and the setup needs roughly twice the memory.

## G4: automated response

![From an A1 alert to a disabled access key](../docs/diagrams/13-g4-soar-response.png)

When rule A1 fires, `dac respond` disables the new access key and writes a record of it to `dac_alerts`. Splunk Free has no alert actions, so the command has to query for new alerts on a schedule. `dac respond` isn't in the CLI yet.

It only runs against the G2 lab account. A false positive here would disable a key someone needs, which is why a real SOC would usually ask for approval first.
