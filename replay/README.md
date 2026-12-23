# Canlı akış ve triage

![Replay, zamanlanmış kurallar, alert'ler ve triage döngüsü](../docs/diagrams/07-live-replay-triage.png)

> **Durum:** Faz 7'de yazılacak.

BOTSv3 2018 tarihli olduğu için "son 5 dakika"ya bakan bir kural onu hiç görmez. Replay, olayların zamanını bugüne kaydırıp Splunk'a gönderir ve kuralların canlı çalışmasını sağlar.

| Dosya | Komut | Ne gönderir |
|---|---|---|
| `background_pool.yml` | `dac replay --continuous` | Yalnızca meşru olaylar, dakikada 50–100, sürekli |
| `attacks.yml` | `dac replay --attack W1` | Bilinen bir saldırı, yalnızca sen isteyince |

**Neden ayrı?** Saldırılar da sürekli akışa karışsaydı kurallar her turda aynı alert'i üretir, gürültü ölçülemezdi. Böylece arka plandan gelen her alert bir FP adayı, `--attack` ile gelen her alert beklenen bir TP olur. İkisini `source` alanı ayırır: `dac:replay:background` ve `dac:replay:attack`.

**Zaman kaydırma:** HEC'e giden zaman ile ham olayın içindeki zaman birlikte değişmelidir, yoksa alanlar birbiriyle çelişir.

**Hacim:** Bu hız günde yaklaşık 70–150 MB eder ve Splunk Free'nin 500 MB/gün sınırının altında kalır. Sysmon olayları tahminden büyük olabilir, gerçek hacmi ölç.

## Triage döngüsü

1. Alert `dac_alerts`'a düşer.
2. `dac triage <alert_id> --verdict tp|fp|benign --note "..."` ile etiketlenir.
3. FP ise allowlist'i veya `_filter` macro'sunu değiştiren bir tuning PR'ı açılır ve PR ilgili `alert_id`'yi anar.
4. CI, bilinen saldırıların hâlâ yakalandığını kontrol eder; merge ve deploy sonrası kural güncellenir.

**Sınırı:** Bu akış gerçek bir ortamdaki değişimi (yeni yazılım, yeni kullanıcı) taklit etmez. Gerçek ve değişen veri G6'dan gelir.
