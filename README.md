# Hybrid Detection-as-Code

Windows ve AWS için tek bir Detection-as-Code sistemi: kurallar Git'te durur, review'dan geçer, otomatik test edilir ve Splunk'a kodla deploy edilir. Veri kaynağı Splunk'ın BOTSv3 veri setidir.

> **Durum:** iskelet. Henüz yazılmış kural yok; `dac` komutları tanımlı ama içleri boş.

## Mimari

![Genel bakış: veri kaynakları, Splunk, kod ve otomasyon, çıktılar](docs/diagrams/00-overview.png)

Loglar soldan Splunk'a girer, kurallar orada çalışır, sağda alert ve raporlar çıkar. Kurallar Splunk'a elle değil, alttaki kod katmanından gider. Kesik çizgili kutular isteğe bağlı genişlemelerdir. Diyagram hedef tasarımı gösterir.

| Merak ettiğin | Sayfa |
|---|---|
| Parçalar ve veri akışı | [Mimari](docs/architecture.md) |
| Splunk nerede çalışıyor, nasıl erişiliyor? | [Altyapı](infra/README.md) |
| Kurallar nasıl test ediliyor? | [Testler](tests/README.md) |
| PR'dan Splunk'a nasıl gidiyor? | [CI/CD](docs/ci_cd.md) |
| `dac` komutları ne yapıyor? | [dac CLI](dac/README.md) |
| Canlı akış ve triage | [Replay](replay/README.md) |
| Coverage nasıl ölçülüyor? | [Raporlar](reports/README.md) |
| Çekirdekten sonra ne var? | [Genişlemeler](extensions/README.md) |
| Bütün diyagramlar | [Diyagramlar](docs/diagrams/README.md) |

## Tespit backlog'u

| # | Dosya adı | ATT&CK | Durum |
|---|---|---|---|
| W1 | `windows/suspicious_powershell_encoded_command` | T1059.001 | Yapılacak |
| W2 | `windows/lsass_access_suspicious_mask` | T1003.001 | Yapılacak |
| W3 | `windows/windows_new_service_installed` | T1543.003 | Yapılacak |
| A1 | `cloud/aws_iam_access_key_created_for_other_user` | T1098.001 | Yapılacak |
| A2 | `cloud/aws_s3_bucket_exposed` | T1530 | Yapılacak |
| A3 | `cloud/aws_cloudtrail_logging_disabled` | T1562.008 | Yapılacak |

Önce Windows kuralları uçtan uca bitirilir, sonra AWS'ye geçilir.

## Klasörler

| Klasör | İçerik |
|---|---|
| `detections/` | Kurallar (security_content YAML), platforma göre |
| `sigma/` | Sigma kaynağı olan kurallar |
| `macros/` | Index macro'ları ve kural başına `_filter` macro'ları |
| `lookups/` | Allowlist'ler: kim, neden, ne zamana kadar |
| `tests/` | Kural başına `test.yml` ve fixture'lar |
| `replay/` | Arka plan akışı ve saldırı setleri |
| `docs/` | ADS dokümanları, ADR'ler, mimari, lab ile saha farkları |
| `dac/` | Python CLI |
| `unit_tests/` | `dac`'ın kendi testleri (pytest) |
| `infra/` | Splunk kurulumu |
| `extensions/` | İsteğe bağlı genişlemeler (G1–G6) |
| `dashboards/`, `reports/` | Dashboard JSON'u ve üretilen raporlar |

## Yeni kural eklemek

Bir kural, aynı adı taşıyan üç yerden oluşur. Şablonları kopyala:

| Şablon | Hedef |
|---|---|
| `templates/detection.yml` | `detections/<platform>/<kural>.yml` |
| `templates/test.yml` | `tests/<platform>/<kural>/test.yml` |
| `templates/ads.md` | `docs/ADS/<kural>.md` |

Sonra yeni bir branch'te PR aç.

## Kurulum

```bash
python -m venv .venv
source .venv/bin/activate      # Windows PowerShell: .venv\Scripts\Activate.ps1
pip install -e ".[dev]"
dac --help
pytest
```

## CI

`pr.yml` her PR'da ve `main`'e push'ta YAML lint ile pytest çalıştırır. Aşağıdakiler ilgili fazda eklenecek ([tasarımı](docs/ci_cd.md)):

| Workflow | Faz | Runner |
|---|---|---|
| `pr.yml`'ye `dac validate`, `contentctl validate` | 3 | GitHub-hosted |
| `botsv3.yml` | 4 | Self-hosted |
| `deploy.yml`, `hygiene.yml` | 5 | Self-hosted |

Self-hosted işler fork PR'larında asla çalıştırılmaz.

## Kurallar

- Parola, token ve gerçek hesap bilgisi repoya girmez. Yerel değerler `.env` dosyasında durur (`.env.example`'a bak).
- Gerçek bir AWS hesabından alınan olay, sanitize edilmeden fixture olamaz.
