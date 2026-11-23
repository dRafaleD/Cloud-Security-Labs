# Gün 26 — Audit Hash Zinciri Uzatma Doğrulaması

[English](notes.md) · [Türkçe](notes.tr.md) · [Python uygulaması](lab.py)

## 25. günden devam
Önceki gün yeni audit checkpoint'in önceki checkpoint'i işaret ettiğini kontrol ettik. Ama **öncekini işaret etmek** günlük geçmişinin gerçekten onun devamı olduğunu tek başına kanıtlamaz.

**Hash chain (hash zinciri):** her yeni kaydın özetinin önceki kaydın hash'ine bağlanması. **Trusted anchor:** bağımsız saklanan son güvenilen kayıt sayısı ve hash. **Extension proof:** eski özetin üzerine yeni olayların eklenmesiyle oluşan yeni özetin doğrulanması.

Kod güvenilen yükseklik 2'den başlar. Yeni olayları sırayla SHA-256 zincirine ekleyerek önce 4'e, sonra 5'e çıkar. Yanlış sıra, atlanan olay numarası, eski kanıtın tekrar oynatılması veya yanlış son hash reddedilir.

**Dikkat:** bu örnek sadece verilen kayıtların hash zincirine uygun olduğunu gösterir; olayların gerçekten gerçekleştiğini kanıtlamaz.

## Çalıştır
```bash
python3 labs/26-hash-chain-extension-proofs-across-audit-epochs/lab.py
python3 test_all.py
```

## Sorular
Eski anchor neden bağımsız saklanmalı? SHA-256 zincirinin doğru olması logların gerçekliğini ispatlar mı? Kayıt sırası niçin önemlidir?

## Sınır
Gerçek cloud audit sistemi veya kriptografik imzalar kullanılmaz.
