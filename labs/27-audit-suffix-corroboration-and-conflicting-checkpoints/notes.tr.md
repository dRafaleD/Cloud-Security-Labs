# Gün 27 — Audit Uzantısı Kanıtları ve Çelişkili Checkpoint'ler

[English](notes.md) · [Türkçe](notes.tr.md) · [Code](lab.py)

26. günde audit hash zincirinin uzantısını yeniden hesapladık. Bugün **hash tutarlılığı** ile bağımsız tanıkların checkpoint gözlemlerini ayırıyoruz. Zincir doğru olsa bile yeterli bağımsız destek olmayabilir. Aynı kaynaktan iki kopya yeni tanık sayılmaz. Çelişkili checkpoint gözlemleri ayrıca raporlanır.

**Sorular:** Uydurulmuş olaylar tutarlı hash zinciri oluşturabilir mi? Kaynak bağımsızlığı neden dışarıdan doğrulanmalı? Kalıcı anchor ve gerçek imza ne sağlar?

Kaynak kimlikleri önceden doğrulanmış varsayılır; gerçek kimlik doğrulama, konsensüs veya cloud bağlantısı yoktur.

## Çalıştır
```bash
python3 labs/27-audit-suffix-corroboration-and-conflicting-checkpoints/lab.py
python3 test_all.py
```
