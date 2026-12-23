# Çıktılar ve coverage

![Rapor girdileri, dac report, Navigator katmanı ve dashboard](../docs/diagrams/09-outputs-reporting.png)

> **Durum:** Faz 7'de yazılacak. `dac report` çıktıları bu klasöre düşer, dashboard JSON'u `dashboards/` altında durur.

**Temel kural:** Bir kuralın var olması coverage değildir. Yalnızca testle doğrulanmış kurallar sayılır.

ATT&CK Navigator katmanındaki renkler:

| Renk | Anlamı |
|---|---|
| Yeşil | BOTSv3'teki gerçek bir TP ile doğrulandı |
| Mavi | `attack_data` ya da sentetik bir TP ile doğrulandı |
| Sarı | Kural var ama doğrulanmadı |
| Gri | Kural yok |

Dashboard ayrıca kural başına alert sayısını, FP oranını, triage bekleyenleri, tuning'in FP sayısını nasıl değiştirdiğini ve bilinen kör noktaları gösterir.
