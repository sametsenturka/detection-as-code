# Altyapı

![AWS kurulumu ve Splunk'a erişim](../docs/diagrams/08-aws-deployment.png)

Splunk, Docker'da (`splunk/splunk`) bir EC2 makinesinde çalışır. Makineye dışarıdan gelen port açık değildir; erişim SSM port yönlendirmesiyledir ve web arayüzü `http://localhost:18000` adresinde açılır. Case'teki plan Splunk'ı yerel makinede çalıştırmaktı; bu değişikliği bir ADR'de gerekçelendir.

`dac` için ayrıca yönetim portu (8089) ve HEC portu (8088) yönlendirilmelidir.

## Diyagramı okumak

- **Giriş yok:** Security group'ta gelen bağlantı kuralı bulunmaz. Tasarım gereği Splunk'ın portları da yalnızca makinenin kendi `127.0.0.1` adresine bağlanır. Splunk Free'de login olmadığı için bu kritik: dışarı açılan bir Free Splunk, parolasız bir admin arayüzü demektir.
- **Tek yol Session Manager:** Tarayıcı bilgisayarda `localhost`'a bağlanır, SSM bunu makineye taşır.
- **Maliyet:** Makine her gece 00:00'da (İstanbul) otomatik durur ve aylık 20 USD'lik bütçe alarmı vardır.
- **Parola** repoda değil, Parameter Store'da durur.

Henüz kurulmayanlar: replay container'ı ve self-hosted runner. Runner diyagramda kişisel bilgisayarda ve aynı tünelin arkasında çizildi; bu bir varsayımdır, kararı [ADR 0004](../docs/decisions/README.md) verecek.

## Faz 1'de eklenecekler

- `docker-compose.yml`: Splunk (sürüm sabit) ve replay servisi
- `splunk/`: `indexes.conf`, `dac_detections` app iskeleti, eklenti listesi
