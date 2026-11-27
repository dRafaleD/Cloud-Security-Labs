# Gün 31 — Kaynak Kapsamı ve Yetki Politikası İncelemesi

[English](notes.md) · [Türkçe](notes.tr.md) · [Code](lab.py)

30. günde zorunlu ve izinli yetkileri karşılaştırdık. Bugün kaynak kimliğini de yetki üçlüsüne ekliyoruz. alpha/report okuma yetkisi beta/report için geçerli değildir. Bilinmeyen kaynaklar otomatik genişletilmez, incelemeye alınır; wildcard semantiği modellenmez. Sekiz senaryo fazla kaynak kapsamı, fazla işlem, eksik zorunlu izin ve bilinmeyen kaynakları kapsar. Hayalî envantere yeni kaynak ekle, açık onay öncesi ve sonrasını karşılaştır. CANDIDATE dağıtım onayı değildir. Gerçek cloud hesabı veya API kullanılmaz.

## Çalıştır
```bash
python3 labs/31-resource-scope-policy-review/lab.py
python3 test_all.py
```
