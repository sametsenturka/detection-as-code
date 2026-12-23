import pytest

from dac.cli import COMMANDS, main


@pytest.mark.parametrize("command", COMMANDS)
def test_unwritten_command_does_not_report_success(command, capsys):
    # Once a command is written, replace this with a real test for it.
    assert main([command]) != 0
    assert "not implemented yet" in capsys.readouterr().err


def test_unknown_command_is_rejected():
    with pytest.raises(SystemExit):
        main(["no-such-command"])
