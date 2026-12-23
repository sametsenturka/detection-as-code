# Mimari

Bu sayfa sistemin parçalarını ve bir olayın loglardan alert'e nasıl geldiğini anlatır. Diyagramlar hedef tasarımı gösterir; hangi parçanın yazıldığını [README](../README.md) takip eder. Diyagramlarda kesik çizgi, isteğe bağlı genişleme (G1–G6) demektir.

## Genel bakış

![Genel bakış: veri kaynakları, Splunk, kod ve otomasyon, çıktılar](diagrams/00-overview.png)

Sistem dört katmandan oluşur ve her katman tek bir soruya cevap verir:

| Katman | Sorusu | Ayrıntı |
|---|---|---|
| 1. Veri kaynakları | Loglar nereden geliyor? | [Aşağıda](#veri-kaynakları) |
| 2. Splunk | Loglar nerede duruyor, kurallar nerede çalışıyor? | [Aşağıda](#splunkın-içi), kurulum: [`infra/`](../infra/README.md) |
| 3. Kod ve otomasyon | Kurallar nasıl yazılıyor, test ediliyor ve Splunk'a gidiyor? | [`dac/`](../dac/README.md), [CI/CD](ci_cd.md), [`tests/`](../tests/README.md) |
| 4. Çıktılar | Sistem ne üretiyor? | [`reports/`](../reports/README.md) |

Veri soldan sağa akar. Kod katmanı veri akışının içinde değildir: Splunk'ı dışarıdan, REST API ile yönetir. Triage'da çıkan bir false positive yeni bir PR olarak kod katmanına döner ve döngü kapanır.

## Veri kaynakları

![Veri kaynaklarının Splunk index'lerine akışı](diagrams/01-data-sources.png)

Çekirdekte iki kaynak vardır ve ikisi de BOTSv3'ten türer:

- **BOTSv3:** 2018 tarihli, hiç değişmeyen veri seti. Testler her seferinde aynı veride çalıştığı için sonuçlar karşılaştırılabilir.
- **Arka plan akışı:** BOTSv3'ün yalnızca meşru olayları, zamanı bugüne kaydırılarak gönderilir. Zamanlanmış kurallar son 5 dakikaya baktığı için bu akış olmadan hiçbir şey görmezler. Ayrıntısı [`replay/`](../replay/README.md) içinde.

G1, G2 ve G6 gerçek kaynaklar ekler ([`extensions/`](../extensions/README.md)). Her kaynak kendi index'ine yazılır, böylece bir sonucun nereden geldiği her zaman bellidir:

| Index | İçerik | Kim yazar |
|---|---|---|
| `botsv3` | BOTSv3 veri seti | Önceden indekslenmiş gelir |
| `replay` | Arka plan akışı ve elle gönderilen saldırılar | `dac replay` (HEC) |
| `dac_alerts` | Kural sonuçları | Kurallar (`collect`) |
| `lab_windows` (G1) | Windows VM'in Sysmon ve Event Log kayıtları | Universal Forwarder |
| `lab_aws` (G2) | Lab hesabının CloudTrail'i | Splunk Add-on for AWS |
| `aws_app` (G6) | E-ticaret hesabının CloudTrail'i | Splunk Add-on for AWS |

## Splunk'ın içi

![Splunk içinde index'ler, macro'lar, kurallar ve alert'ler](diagrams/02-splunk-internals.png)

1. **Index macro'ları** index adlarını kurallardan gizler. Kural `index=botsv3` değil `` `dac_cloudtrail` `` yazar. Yeni bir kaynak eklenince yalnızca macro değişir, kurallar aynı kalır.
2. **`dac_detections` app'i** repodan deploy edilen her şeyi taşır: kurallar (saved search), kural başına `_filter` macro'ları ve allowlist'ler. Splunk arayüzünden elle kural eklenmez.
3. **`dac_alerts`** kural sonuçlarını tutar. Enterprise Security olmadığı için "notable event"in karşılığı budur.
4. **`dac_triage`** analistin kararını tutar: `tp`, `fp` ya da `benign`.

Aynı kural iki modda çalışır:

| | Test modu | Canlı mod |
|---|---|---|
| Ne zaman | PR ve deploy sırasında | Her 5 dakikada bir |
| Hangi veri | `botsv3`, sabit zaman aralığı | `replay` (ve genişlemelerin index'leri), son 5 dakika |
| Sorusu | Kural doğru mu? | Kural canlı akışta çalışıyor mu, ne kadar gürültü üretiyor? |

## Bir kuralın yolculuğu

![Bir kuralın yazımdan triage'a kadar sekiz adımı](diagrams/06-rule-journey.png)

Mavi adımlar Git ve CI'da, gri adımlar Splunk'ta geçer. Triage bir false positive bulursa kuralın mantığına değil, önce allowlist'e veya `_filter` macro'suna dokunan bir tuning PR'ı açılır. Bu PR aynı testlerden geçtiği için tuning'in gerçek bir saldırıyı da susturmadığı kontrol edilmiş olur.

## Bütün diyagramlar

Liste ve düzenleme talimatı: [`docs/diagrams/`](diagrams/README.md).
