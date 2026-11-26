# Gün 30 — Politika İncelemesi ve Gerekli Erişim Regresyonları

[English](notes.md) · [Türkçe](notes.tr.md) · [Code](lab.py)

29. günde politika öncesi ve sonrası yetkileri karşılaştırdık. Bugün aday etkili izinleri iki ayrı kümeye göre değerlendiriyoruz: iş için zorunlu erişim ve izin verilen azami erişim. Fazla yetki kadar gerekli yetkinin kaybolması da sorun oluşturabilir. Yedi senaryo izinli ekleme, fazla yetki, bozulan okuma erişimi ve boş politika içerir. Operator okuma yetkisini iki sözleşmeye de zorunlu olarak ekle ve sonuçları karşılaştır. CANDIDATE otomatik onay değildir. Gerçek IAM koşulları ve sağlayıcı semantiği modellenmez; cloud API kullanılmaz.

## Çalıştır
```bash
python3 labs/30-policy-review-and-required-access-regressions/lab.py
python3 test_all.py
```
