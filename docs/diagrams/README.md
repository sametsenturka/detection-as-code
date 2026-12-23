# Diyagramlar

Bütün diyagramlar tek bir kaynaktan gelir: `dac-diagrams.drawio` (her diyagram ayrı sayfa). PNG'ler dokümanlarda gösterilen çıktılardır.

| Diyagram | Ne anlatır | Açıklandığı yer |
|---|---|---|
| [00](00-overview.png) | Dört katman, genel bakış | [Mimari](../architecture.md#genel-bakış) |
| [01](01-data-sources.png) | Veri kaynakları ve index'ler | [Mimari](../architecture.md#veri-kaynakları) |
| [02](02-splunk-internals.png) | Splunk'ın içi | [Mimari](../architecture.md#splunkın-içi) |
| [03](03-repo-and-cli.png) | Repo klasörleri ve `dac` komutları | [`dac/`](../../dac/README.md) |
| [04](04-ci-cd.png) | CI/CD workflow'ları | [CI/CD](../ci_cd.md) |
| [05](05-test-strategy.png) | Test katmanları ve kural durumları | [`tests/`](../../tests/README.md) |
| [06](06-rule-journey.png) | Bir kuralın yolculuğu | [Mimari](../architecture.md#bir-kuralın-yolculuğu) |
| [07](07-live-replay-triage.png) | Canlı akış, alert ve triage | [`replay/`](../../replay/README.md) |
| [08](08-aws-deployment.png) | AWS kurulumu ve erişim | [`infra/`](../../infra/README.md) |
| [09](09-outputs-reporting.png) | Çıktılar ve coverage | [`reports/`](../../reports/README.md) |
| [10](10-g1-windows-lab.png) | G1: canlı Windows saldırıları | [`extensions/`](../../extensions/README.md#g1-canlı-windows-saldırıları) |
| [11](11-g2-g6-cloudtrail.png) | G2 ve G6: CloudTrail toplama | [`extensions/`](../../extensions/README.md#g2-ve-g6-cloudtrail-toplama) |
| [12](12-g3-staging-production.png) | G3: staging ve production | [`extensions/`](../../extensions/README.md#g3-staging-ve-production) |
| [13](13-g4-soar-response.png) | G4: otomatik müdahale | [`extensions/`](../../extensions/README.md#g4-otomatik-müdahale) |

## Bir diyagramı değiştirmek

1. `dac-diagrams.drawio` dosyasını [app.diagrams.net](https://app.diagrams.net) üzerinde aç ve ilgili sayfayı düzenle.
2. O sayfayı PNG olarak dışa aktar (zoom %200) ve aynı adla bu klasöre koy.
3. `.drawio` ile PNG'yi aynı commit'te gönder, yoksa ikisi birbirinden ayrılır.

Repo public: diyagramlara hesap ID'si, instance ID'si, ARN veya IP yazılmaz.
