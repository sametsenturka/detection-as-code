import pytest

from dac.cli import COMMANDS, main


@pytest.mark.parametrize("command", COMMANDS)
def test_unwritten_command_does_not_report_success(command, capsys):
    # Bir komutu yazdığında bu testi o komutun gerçek testiyle değiştir.
    assert main([command]) != 0
    assert "henüz yazılmadı" in capsys.readouterr().err


def test_unknown_command_is_rejected():
    with pytest.raises(SystemExit):
        main(["yok-boyle-bir-komut"])
