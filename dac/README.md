# dac CLI

![Repo klasörleri, dac komutları ve hedefleri](../docs/diagrams/03-repo-and-cli.png)

Soldan sağa oku: komut neyi okur, ne yapar, neyi değiştirir. İki CI runner'ı da aynı aracı çalıştırır; workflow dosyaları yalnızca hangi komutun hangi sırayla çalışacağını söyler.

> **Durum:** komutlar tanımlı ama içleri boş. Yazılmamış bir komut `2` ile çıkar, böylece CI'da "geçti" gibi görünmez.

| Komut | Görevi | Faz |
|---|---|---|
| `dac validate` | Kural şeması, ATT&CK ID ve ADS başlıklarını kontrol eder | 3 |
| `dac convert` | Sigma kurallarını SPL'e çevirir | 3 |
| `dac fixtures` | BOTSv3 olaylarını fixture olarak dışa aktarır | 3 |
| `dac test` | Kuralları test eder: unit, evasion, botsv3, integration | 4 |
| `dac deploy` | Repodaki kuralları Splunk'a yazar | 5 |
| `dac drift` | Splunk ile repo arasındaki farkı raporlar | 5 |
| `dac replay` | Olayları HEC ile `replay` index'ine gönderir | 7 |
| `dac triage` | Bir alert'i `tp`, `fp` ya da `benign` olarak etiketler | 7 |
| `dac report` | Coverage raporu ve Navigator katmanı üretir | 7 |

`dac`'ın kendi testleri [`unit_tests/`](../unit_tests/) altındadır. Tespitleri test eden araç test edilmezse sonuçlarına da güvenilemez.
