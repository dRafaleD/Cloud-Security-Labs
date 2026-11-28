# Gün 32 — Ortam Kapsamına Göre Yetki İncelemesi

[English](notes.md) · [Türkçe](notes.tr.md) · [Code](lab.py)

31. günde kaynak kapsamı incelendi. Bugün hayalî etkili izinlere ortam alanı ekliyoruz. Development rapor yazma izni production için geçerli sayılmaz. Gerekli erişim ile izin verilen azami erişim ayrı kümelerdir. Sekiz senaryo ve iki kontrol; izinli geliştirme, beklenmeyen üretim izni, eksik okuma ve bilinmeyen ortamı kapsar. Salt okunur staging gereksinimi ekle ve iki sözleşmeyi güncelle. CANDIDATE gerçek deployment onayı değildir. Gerçek IAM koşulları veya cloud API kullanılmaz.

## Çalıştır
```bash
python3 labs/32-environment-scoped-permission-review/lab.py
python3 test_all.py
```
