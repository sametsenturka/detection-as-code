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
| Bütün diyagramlar | [Bu sayfada, aşağıda](#diyagramlar) |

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

## Diyagramlar

Genel bakış [yukarıda](#mimari). Diyagramlar hedef tasarımı gösterir; kesik çizgi isteğe bağlı genişleme demektir. Düzenlenebilir kaynak: [`docs/diagrams/`](docs/diagrams/README.md).

### Çekirdek

#### Veri kaynakları

Logların nereden geldiği ve hangi index'e yazıldığı. Her kaynağın kendi index'i var, böylece bir sonucun nereden geldiği hep bellidir. [Ayrıntı](docs/architecture.md#veri-kaynakları)

![Veri kaynakları](docs/diagrams/01-data-sources.png)

#### Splunk'ın içi

Index macro'ları index adlarını kurallardan gizler, kurallar `dac_detections` app'inde çalışır, sonuçlar `dac_alerts`'a yazılır. [Ayrıntı](docs/architecture.md#splunkın-içi)

![Splunk'ın içi](docs/diagrams/02-splunk-internals.png)

#### Repo ve dac CLI

Her `dac` komutunun neyi okuduğu ve neyi değiştirdiği. [Ayrıntı](dac/README.md)

![Repo ve dac CLI](docs/diagrams/03-repo-and-cli.png)

#### CI/CD

Dört workflow ve iki runner. Splunk'a erişen işler yalnızca self-hosted runner'da çalışır. Bugün yalnızca `pr.yml` var. [Ayrıntı](docs/ci_cd.md)

![CI/CD](docs/diagrams/04-ci-cd.png)

#### Test katmanları

Bir kural production'a geçmek için ilk beş katmanı geçer. Altıncısı kör noktaları belgeler, PR'ı bloklamaz. [Ayrıntı](tests/README.md)

![Test katmanları](docs/diagrams/05-test-strategy.png)

#### Bir kuralın yolculuğu

Yazımdan triage'a sekiz adım. False positive çıkarsa bir tuning PR'ı ile döngü baştan başlar. [Ayrıntı](docs/architecture.md#bir-kuralın-yolculuğu)

![Bir kuralın yolculuğu](docs/diagrams/06-rule-journey.png)

#### Canlı akış ve triage

Meşru olaylar sürekli akar, saldırılar yalnızca elle gönderilir. Böylece gürültü ölçülebilir. [Ayrıntı](replay/README.md)

![Canlı akış ve triage](docs/diagrams/07-live-replay-triage.png)

#### AWS kurulumu ve erişim

Splunk'a dışarıdan açık port yok; erişim yalnızca Session Manager tüneliyle. Replay container'ı ve runner henüz kurulmadı. [Ayrıntı](infra/README.md)

![AWS kurulumu ve erişim](docs/diagrams/08-aws-deployment.png)

#### Çıktılar ve coverage

Yalnızca testle doğrulanmış kurallar coverage sayılır. [Ayrıntı](reports/README.md)

![Çıktılar ve coverage](docs/diagrams/09-outputs-reporting.png)

### İsteğe bağlı genişlemeler

#### G1: canlı Windows saldırıları

Atomic Red Team bir VM'de saldırıyı çalıştırır, loglar Splunk'a gider ve aynı kurallar denenir. [Ayrıntı](extensions/README.md#g1-canlı-windows-saldırıları)

![G1: canlı Windows saldırıları](docs/diagrams/10-g1-windows-lab.png)

#### G2 ve G6: CloudTrail toplama

İki AWS hesabı aynı yolu kullanır. Lab hesabında saldırı çalıştırılır, e-ticaret hesabında asla. [Ayrıntı](extensions/README.md#g2-ve-g6-cloudtrail-toplama)

![G2 ve G6: CloudTrail toplama](docs/diagrams/11-g2-g6-cloudtrail.png)

#### G3: staging ve production

Kural önce staging'de test edilir, production'a bir insanın onayıyla geçer. [Ayrıntı](extensions/README.md#g3-staging-ve-production)

![G3: staging ve production](docs/diagrams/12-g3-staging-production.png)

#### G4: otomatik müdahale

A1 alert'i gelince oluşturulan access key lab hesabında otomatik kapatılır. [Ayrıntı](extensions/README.md#g4-otomatik-müdahale)

![G4: otomatik müdahale](docs/diagrams/13-g4-soar-response.png)
