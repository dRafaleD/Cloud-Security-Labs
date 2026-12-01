# Gün 35 — Politika Değişikliği Yetki Farkı

## Kavram

Tam eşleşmeli eğitim modelinde etkin izinleri allow eksi deny olarak hesapla. Yeni verilen, kaldırılan ve korunan izinleri ayrı incele. Bu tam kapsamlı bulut IAM motoru değildir.

## Çözümlü örnek

Eski allow={read,write}, deny={write}; yeni allow={read,list}: list verilir, read korunur, write zaten etkin değildi.

## Yerel uygulama

1. [Uygulama kodunu](lab.py) oku; örneğin sonucunu tahmin et.
2. Bu klasörde çalıştır:

```sh
python -m unittest -v test_lab.py
```

3. [Regresyon testlerini](test_lab.py) incele ve her sınır durumunu belirle.
4. Bir sentetik girdiyi değiştir; beklenen ve gözlenen sonucu karşılaştır.

## Mini görev

(principal, resource, action) üçlüleri kullan ve ortam bazında izinleri karşılaştır.

## Tekrar soruları

- Sonuç hangi varsayımlara dayanıyor?
- Hangi sınır durumu kararı değiştirir?
- Bu model gerçek bir sistem hakkında neyi kanıtlamaz?

Sadece sentetik yerel veriler kullan; dış servis gerekmez.

[🇬🇧 English](notes.md)
