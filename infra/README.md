# Altyapı

Splunk, Docker'da (`splunk/splunk`) bir EC2 makinesinde çalışır. Makineye dışarıdan gelen port açık değildir; erişim SSM port yönlendirmesiyledir ve web arayüzü `http://localhost:18000` adresinde açılır. Case'teki plan Splunk'ı yerel makinede çalıştırmaktı; bu değişikliği bir ADR'de gerekçelendir.

`dac` için ayrıca yönetim portu (8089) ve HEC portu (8088) yönlendirilmelidir.

Faz 1'de buraya eklenecekler:

- `docker-compose.yml`: Splunk (sürüm sabit) ve replay servisi
- `splunk/`: `indexes.conf`, `dac_detections` app iskeleti, eklenti listesi
