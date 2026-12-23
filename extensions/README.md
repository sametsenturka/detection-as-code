# Genişlemeler (isteğe bağlı)

Çekirdek bittikten sonra eklenir ve birbirinden bağımsızdır. Hiçbiri henüz kurulmadı.

| # | Genişleme | Ne kazandırır |
|---|---|---|
| G1 | [Atomic Red Team ile Windows](#g1-canlı-windows-saldırıları) | Gerçek saldırı telemetrisi |
| G2 | [Stratus Red Team ile AWS](#g2-ve-g6-cloudtrail-toplama) | Gerçek CloudTrail ve gecikmesi |
| G3 | [Staging ve production](#g3-staging-ve-production) | Ortam ayrımı ve onaylı geçiş |
| G4 | [Otomatik müdahale](#g4-otomatik-müdahale) | Tespitten aksiyona geçiş |
| G5 | Mentörden PR review'u | Gerçek ekip dinamiği ([kural yolculuğundaki](../docs/architecture.md#bir-kuralın-yolculuğu) merge adımı) |
| G6 | [E-ticaret hesabının CloudTrail'i](#g2-ve-g6-cloudtrail-toplama) | Gerçek ve değişen meşru veri |

## G1: canlı Windows saldırıları

![Atomic Red Team, Sysmon ve Splunk arasındaki akış](../docs/diagrams/10-g1-windows-lab.png)

Atomic Red Team saldırıyı VM'de çalıştırır, Sysmon ve Event Log kaydeder, Universal Forwarder Splunk'a gönderir. W1–W3 kuralları değişmez; yalnızca `` `dac_sysmon` `` macro'suna `lab_windows` eklenir.

- Testler **yalnızca VM'de** çalışır, asla kişisel bilgisayarda. Her testten sonra `-Cleanup` ya da snapshot'a dönüş.
- Defender'ın durdurduğu test tespit sayılmaz, `blocked_by_av` olarak raporlanır.
- **Açık nokta:** Splunk EC2'de ve dışarıya kapalı olduğu için 9997 bağlantısı SSM tüneliyle çizildi. Bu yol henüz denenmedi.

## G2 ve G6: CloudTrail toplama

![İki AWS hesabından Splunk'a CloudTrail toplama](../docs/diagrams/11-g2-g6-cloudtrail.png)

İki hesap aynı yolu kullanır: CloudTrail logu S3'e yazar, S3 SQS'e haber verir, Splunk Add-on for AWS kuyruğu dinleyip dosyayı alır. Bağlantıyı Splunk başlattığı için dışarıya port açmak gerekmez.

| | G2: lab hesabı | G6: e-ticaret hesabı |
|---|---|---|
| Amaç | Saldırı üretmek (TP kaynağı) | Gerçek meşru veri (FP kaynağı) |
| Saldırı çalıştırılır mı? | Evet, Stratus Red Team ile | **Asla** |
| Index | `lab_aws` | `aws_app` |
| Önce yapılacak | Bütçe alarmı | Gizlilik kontrolü |

- Splunk'ın IAM kimliği yalnızca ilgili kuyruğu ve bucket'ı okuyabilir.
- G6'dan gelen hiçbir olay sanitize edilmeden bu public repoya girmez.
- Her Stratus testinden sonra `stratus cleanup`, ardından `stratus status`.

## G3: staging ve production

![Staging, onay adımı ve production](../docs/diagrams/12-g3-staging-production.png)

Kural önce staging Splunk'ına gider ve orada entegrasyon testinden geçer. Production'a geçiş, GitHub Environment üzerinden bir insanın onayını bekler. `staging` kuralları yalnızca staging'e, `production` kuralları ikisine birden gider. İki Splunk da aynı veriyi alır; RAM ihtiyacı yaklaşık iki katına çıkar.

## G4: otomatik müdahale

![A1 alert'inden access key'in kapatılmasına kadar akış](../docs/diagrams/13-g4-soar-response.png)

A1 alert'i geldiğinde `dac respond` oluşturulan access key'i devre dışı bırakır ve yaptığını `dac_alerts`'a geri yazar. Splunk Free'de alert action olmadığı için komut alert'leri kendisi sorgular. `dac respond` henüz CLI'da tanımlı değil, bu genişlemeyle eklenecek.

**Yalnızca G2'deki lab hesabında çalışır.** Yanlış bir alert meşru bir anahtarı da kapatabilir; sahada bu yüzden genellikle önce bir onay adımı olur.
