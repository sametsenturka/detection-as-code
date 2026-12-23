# Kural testleri

![Altı test katmanı ve kural durumları](../docs/diagrams/05-test-strategy.png)

## Test katmanları

Katmanlar ucuzdan pahalıya sıralıdır. Bir kuralın production'a geçmesi için ilk beş katmanı geçmesi gerekir.

1. **Statik:** YAML, şema, ATT&CK ID ve ADS başlıkları doğru mu?
2. **Unit:** SPL, TP fixture'larını bulup FP fixture'larını atlıyor mu?
3. **BOTSv3 doğrulama:** Kural tam veri setinde beklenen saldırıları buluyor mu?
4. **Gürültü:** Aynı veri setinde kaç yanlış sonuç dönüyor?
5. **Entegrasyon:** Deploy edilen kural, gönderilen bir saldırıda gerçekten alert üretiyor mu?
6. **Dayanıklılık (evasion):** Bilinen atlatma yöntemlerinde ne oluyor? Bu katman PR'ı bloklamaz; bulunan kör noktalar ADS'ye yazılır.

3. katmanda bir TP kaçarsa rapor iki durumu ayırmalıdır: olay index'te hiç yok ya da alan çıkarılamıyor (veri sorunu), olay var ama kural yakalamıyor (kural sorunu).

## Kural durumları

`experimental` → `staging` → `production` → `deprecated`. Production'a geçiş, yalnızca `dac.stage` alanını değiştiren ayrı bir PR'dır.

## Bir kuralın test klasörü

```text
tests/<platform>/<kural>/
├── test.yml          # zaman aralığı, beklenen TP'ler, FP eşiği
├── tp_botsv3.json    # yakalanması gereken olaylar
├── fp_botsv3.json    # benzeyen ama meşru olaylar
└── evasion.json      # atlatma varyantları (sentetik)
```

Şablon: [`templates/test.yml`](../templates/test.yml). Fixture'lar gerçek bir AWS hesabından geliyorsa önce sanitize edilir.
