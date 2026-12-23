# Infrastructure

![AWS setup and access to Splunk](../docs/diagrams/08-aws-deployment.png)

Splunk runs in Docker (`splunk/splunk`) on an EC2 instance. The original plan was to run it locally; the move to EC2 still needs a decision record.

The security group has no inbound rules. To open Splunk, forward its web port through SSM Session Manager and go to `http://localhost:18000`. `dac` will also need the management port (8089) and the HEC port (8088) forwarded.

Splunk's ports should only be bound to `127.0.0.1` on the instance. Splunk Free has no login, so an exposed port would give anyone admin access.

The instance stops every night at 00:00 Istanbul time, and there is a budget alert at 20 USD a month. The admin password is in Parameter Store.

The replay container and the self-hosted runner aren't set up yet. The diagram puts the runner on my own computer, behind the same tunnel, but that isn't decided. It will be settled in [decision 0004](../docs/decisions/README.md).

## Still to add in phase 1

- `docker-compose.yml` with a pinned Splunk version and the replay service
- `splunk/` with `indexes.conf`, the `dac_detections` app skeleton and the list of add-ons
