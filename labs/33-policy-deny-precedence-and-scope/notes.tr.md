# Gün 33 — Politika Deny Önceliği ve Kapsamı

## Öğrenme hedefi

Bu örnek politika modelinde eşleşen açık deny, allow kararından önceliklidir. Eşleşme yoksa varsayılan deny uygulanır. Eylem, kaynak ve ortamı birlikte kontrol et.

## Çözümlü örnek

Aynı production kaynağı için read allow ve deny varsa deny geçerlidir; ilgisiz deny dev allow kararını etkilemez.

## Yerel uygulama

`lab.py` dosyasındaki sentetik örnekleri çalıştır. Önce sonucu tahmin et, ardından assertion sonuçlarıyla karşılaştır. Gerçek sistem, ağ bağlantısı veya kimlik bilgisi gerekmez.

## Tekrar soruları

1. Olumlu bir sonuca varmadan önce hangi değişmez koşul doğrulanmalı?
2. Örnekteki sınır durumunun sonucu nedir?
3. Bu model hangi sonuçları desteklemez?

## Mini görev

Uygun olduğu ölçüde boş girdi, tam sınır ve çelişkili girdi için birer örnek ekle. Çalıştırmadan önce beklenen sonucu yaz.

## Sınırlamalar

Bu bir eğitim modelidir; üretim güvenlik kontrolü değildir. Bilinmeyen sonuçları doğrulanmış negatiflerden ayır.
