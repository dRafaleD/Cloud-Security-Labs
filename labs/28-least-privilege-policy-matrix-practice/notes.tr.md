# Gün 28 — Uygulama Günü: En Az Yetki ve Politika Değerlendirme

[English](notes.md) · [Türkçe](notes.tr.md) · [Code](lab.py)

Sağlayıcıdan bağımsız hayalî IAM karar motorunu incele. Önce aktif kimlik ve tenant doğrulanır, sonra rol/işlem/kaynak kuralları karşılaştırılır. İzin yoksa varsayılan ret, hem allow hem deny varsa açık ret uygulanır.

| Örnek | Beklenen |
|---|---|
| Reader raporu okur | ALLOW |
| Reader raporu yazar | DEFAULT_DENY |
| Operator raporu yazar | ALLOW |
| Operator audit yazar, çelişkili iki kural var | EXPLICIT_DENY |
| Auditor audit okur | ALLOW |
| Başka tenant erişimi | DENY_TENANT |
| Pasif kullanıcı | DENY_IDENTITY |

**Alıştırmalar:** Rol/işlem/kaynak matrisi çiz. 16 sonucu tahmin et ve izinleri say. Kasıtlı çelişen allow kuralını kaldırıp reddin kaldığını doğrula. Audit özetleri için salt okunur rol ekle ve olumlu/olumsuz testler yaz. Açık ret ile izin bulunmaması arasındaki farkı açıkla.

Beklenen özet: 16 policy cases + 1 aggregate check passed. Gerçek AWS/Azure/GCP politikası, hesap, kimlik bilgisi veya ağ çağrısı yoktur.

## Çalıştır
```bash
python3 labs/28-least-privilege-policy-matrix-practice/lab.py
python3 test_all.py
```
