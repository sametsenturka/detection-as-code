"""The dac command line. Commands are declared here and written phase by phase."""

import argparse
import sys

# command -> (description, phase it will be written in)
COMMANDS = {
    "validate": ("Check rule schema, ATT&CK ID and ADS headings", 3),
    "convert": ("Convert Sigma rules to SPL", 3),
    "fixtures": ("Export BOTSv3 events as test data", 3),
    "test": ("Test the rules (unit, evasion, botsv3, integration)", 4),
    "deploy": ("Write the rules in the repo to Splunk", 5),
    "drift": ("Report differences between Splunk and the repo", 5),
    "replay": ("Send events to the replay index over HEC", 7),
    "triage": ("Mark an alert as tp, fp or benign", 7),
    "report": ("Build the coverage report and Navigator layer", 7),
}


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="dac", description="Detection-as-Code CLI")
    commands = parser.add_subparsers(dest="command", required=True)
    for name, (help_text, phase) in COMMANDS.items():
        commands.add_parser(name, help=f"{help_text} (phase {phase})")
    return parser


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    phase = COMMANDS[args.command][1]
    # Don't return 0: an empty command must not pass in CI.
    print(f"dac {args.command}: not implemented yet (phase {phase})", file=sys.stderr)
    return 2


if __name__ == "__main__":
    sys.exit(main())
