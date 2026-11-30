# Gün 34 — Deny Önceliği Politika Regresyon Matrisi

## Temel kavram

İki politika sürümünü gerekli ve yasak erişim matrisine göre karşılaştır. Tam kapsamlı bu modelde deny, allow'dan önceliklidir. Yeni aşırı yetki ve gerekli yetki kaybı önemlidir; mevcut ihlaller de görünür kalır.

## Çözümlü örnek

Dev read: allow→deny = missing access; prod write: deny→allow = excess access.

## Yerel uygulama

```sh
python lab.py
python -m unittest -v test_lab.py
```

[Uygulama](lab.py) ve [regresyon testlerini](test_lab.py) incele. Çalıştırmadan önce negatif ve sınır durumlarının sonucunu tahmin et.

## Mini görev

Başlangıç ihlali ekle ve yeni regresyondan farkını göster.

## Sınırlamalar

Yalnızca sentetik verileri kullan. Varsayımları ve bilinmeyen sonuçları ayrı kaydet; bu model üretim kontrolü değildir.
