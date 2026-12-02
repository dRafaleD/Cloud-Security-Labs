# Gün 36 — Kapsamlı Yetki Değişikliği İncelemesi

## Kavram

İzinleri yalnız eylem yerine kullanıcı, ortam, kaynak ve eylem dörtlüsüyle temsil et. Önce/sonra etkin kümeleri karşılaştır ve her yeni tam eşleşmeli yetki için açık onay iste. Modelde wildcard, kalıtım veya sağlayıcıya özel semantik yoktur; bir inceleme alıştırmasıdır, bulut yetkilendirme motoru değildir.

## Çözümlü örnek

alice/dev/reports/read onayı alice/prod/reports/read yetkisini kapsamaz. Açık deny eşleşen yetkiyi fark hesabından önce kaldırır.

## Yerel uygulama

[Uygulamayı](lab.py) oku ve örnek sonucu tahmin et.

```sh
python -m unittest -v test_lab.py
```

[Testlerde](test_lab.py) bir sınır durumunu değiştir ve sonucu kaydet.

## Mini görev

İki kullanıcı ve ortam içeren sentetik değişiklik incelemesi oluştur. Yeni, kaldırılan ve onaysız yetkileri ayır. Yeni yetki olmamasının tüm politikanın güvenli olduğunu neden kanıtlamadığını açıkla.

## Tekrar

- Hangi varsayımlar kullanılıyor?
- Hangi durumda sonuç reddediliyor?
- Bu sonuç neyi kanıtlamaz?

Yalnızca sentetik yerel örnekler kullan.

[English](notes.md)
