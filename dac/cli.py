"""dac komut satırı. Komutlar tanımlı, içleri ilgili fazda yazılacak."""

import argparse
import sys

# komut -> (açıklama, yazılacağı faz)
COMMANDS = {
    "validate": ("Kural şeması, ATT&CK ID ve ADS başlıklarını kontrol et", 3),
    "convert": ("Sigma kurallarını SPL'e çevir", 3),
    "fixtures": ("BOTSv3 olaylarını fixture olarak dışa aktar", 3),
    "test": ("Kuralları test et (unit, evasion, botsv3, integration)", 4),
    "deploy": ("Repodaki kuralları Splunk'a yaz", 5),
    "drift": ("Splunk ile repo arasındaki farkı raporla", 5),
    "replay": ("Olayları HEC ile replay index'ine gönder", 7),
    "triage": ("Bir alert'i tp, fp ya da benign olarak etiketle", 7),
    "report": ("Coverage raporu ve Navigator katmanı üret", 7),
}


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="dac", description="Detection-as-Code CLI")
    commands = parser.add_subparsers(dest="command", required=True)
    for name, (help_text, phase) in COMMANDS.items():
        commands.add_parser(name, help=f"{help_text} (Faz {phase})")
    return parser


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    phase = COMMANDS[args.command][1]
    # 0 dönmüyoruz: boş bir komut CI'da "geçti" gibi görünmemeli.
    print(f"dac {args.command}: henüz yazılmadı (Faz {phase})", file=sys.stderr)
    return 2


if __name__ == "__main__":
    sys.exit(main())
