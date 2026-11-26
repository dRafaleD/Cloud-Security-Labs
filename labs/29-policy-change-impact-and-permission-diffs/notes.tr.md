# Gün 29 — Politika Değişiklik Etkisi ve Yetki Farkları

[English](notes.md) · [Türkçe](notes.tr.md) · [Code](lab.py)

28. günde hayalî IAM kurallarını değerlendirdik. Bugün yayın öncesi politika değişikliklerini küçük rol/işlem/kaynak matrisi üzerinde inceliyoruz. Yalnızca kural sayısını değil, açık retlerden sonra gerçekten etkin olan yetkileri karşılaştırıyoruz. Öneri istenen audit okuma yetkisini, istenmeyen silme yetkisini ve açık ret nedeniyle etkisiz kalan bir allow kuralını içerir.

**Alıştırma:** etkin eklenen ve kaldırılan izinleri tahmin et. Beklenmeyen yetkiyi çıkarıp temiz öneriyi doğrula. Operator yazma iznini kaldırarak yetki daraltmasını incele. Beklenen ek yetkinin neden ayrıca onay gerektirdiğini açıkla.

Sekiz assertion vardır. Wildcard, koşullu ve kalıtsal gerçek IAM kuralları modellenmez. Gerçek cloud hesabı veya kaynak değişikliği yoktur.

## Çalıştır
```bash
python3 labs/29-policy-change-impact-and-permission-diffs/lab.py
python3 test_all.py
```
