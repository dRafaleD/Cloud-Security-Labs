# Gün 25 — Audit Tanık Epoch'ları Arasında Zincir Sürekliliği

[English](notes.md) · [Türkçe](notes.tr.md) · [Python uygulaması](lab.py)

## 24. günden devam
Önceki gün iki geçerli tanık onayıyla üyelik değişikliğini yaptık. Şimdi yeni tanık döneminin **eski audit geçmişiyle bağlantılı** kalması gerektiğini inceliyoruz.

**Epoch bridge:** bir üyelik döneminden diğerine geçiş kaydı. **Checkpoint anchor:** önceden güvenilen olay sayısı ve son hash. **Consistency proof:** yeni günlük geçmişinin eskisini gerçekten içerdiğini matematiksel olarak gösterebilen kanıt.

Hayalî sistem epoch 1'de `a,b,c` tanıklarını kullanıyor. Epoch 2'ye `b,c` geçmek için eski üyelerden iki farklı geçerli onay alıyor. Yeni checkpoint, eskisinin kimliğini taşımak zorunda. Yanlış önceki hash `BROKEN_BRIDGE`; eski epoch'a dönüş `INVALID_EPOCH` oluyor.

**Önemli:** bu uygulama yalnızca iddiaları karşılaştırır. Gerçek append-only süreklilik için kriptografik consistency proof gerekir.

## Çalıştır
```bash
python3 labs/25-witness-epoch-bridges-and-audit-continuity/lab.py
python3 test_all.py
```

## Sorular
Üyelik değişimi eski log geçmişini neden korumalı? Kopyalanan imza neden ikinci tanık değildir? Eski checkpoint'i yazmak gerçek uzatma kanıtı mıdır?

## Sınır
Tamamen yerel Python örneği; gerçek cloud, tanık veya şeffaflık günlüğü yoktur.
