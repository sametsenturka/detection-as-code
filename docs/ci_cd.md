# CI/CD

![Dört workflow ve çalıştıkları runner'lar](diagrams/04-ci-cd.png)

Diyagram hedef tasarımdır. Bugün yalnızca `pr.yml` var ve YAML lint ile pytest çalıştırıyor. Diğerleri Faz 3–5'te eklenecek.

## Neden iki runner?

- **GitHub-hosted runner** GitHub'ın bulutundadır ve bizim Splunk'ı göremez. Splunk gerektirmeyen işleri yapar; unit testler için geçici bir Splunk container'ı açar.
- **Self-hosted runner** Splunk'a `localhost` üzerinden erişir. BOTSv3 testi, deploy, drift ve rapor onun işidir. Repo public olduğu için fork PR'larında asla çalışmaz, yoksa bir yabancının kodu bu makinede çalışabilirdi.

## Workflow'lar

| Workflow | Tetikleyici | Ne yapar |
|---|---|---|
| `pr.yml` | Her PR | Kuralı statik olarak ve fixture'larla test eder, sonucu PR'a yazar |
| `botsv3.yml` | Elle, merge'den önce | Kuralı tam veri setinde çalıştırır, sonucu PR'a yazar |
| `deploy.yml` | `main`'e push | Tekrar test eder, deploy eder, bir saldırı gönderip alert'in geldiğini kontrol eder |
| `hygiene.yml` | Her gün | Drift'i ve veri kaynaklarını kontrol eder, rapor üretir |

## İlkeler

- **Deploy deklaratiftir:** "Şu kuralı ekle" değil, "repo neyse Splunk da o olsun". Bu yüzden rollback bir `git revert`'tir.
- **Drift ezilmez, raporlanır:** Arayüzden yapılan bir değişiklik acil bir müdahale olabilir; kararı insan verir.
- **Yetki dardır:** Runner `admin` parolası değil, yalnızca `dac_detections` app'ini yönetebilen bir token kullanır. HEC token'ı yalnızca `replay` index'ine yazar. Token'lar repoda durmaz.
