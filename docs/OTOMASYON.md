# Yenileme otomasyonu (tasarım)

Amaç: indeksi elle uğraşmadan güncel tutmak; bir değişiklik her zaman **insan onaylı PR** olarak gelir.

1. **Kaynak:** skills.sh genel listesi (kota korumalı; 429 görülürse dur, ertesi gün devam). Yalnız bilinmeyen kimlikler çekilir.
2. **Birleştir → tekilleştir:** kimliğe göre tekil; ad bazında en çok kurulan kaynak kanonik.
3. **Filtre:** kanonik + kurulum ≥ 50 → `index/candidates.jsonl.gz`.
4. **Doğrula (CI):** şema (`id,name,source,installs`), ad tekrarı yok, boyut ≤ 10 MB, açıklama ≤ 200 karakter, sır deseni yok.
5. **PR:** fark özeti (eklenen/çıkan/sayı değişimi) ile; otomatik birleştirme yok.
6. **Sıklık:** haftalık artış, aylık geniş tarama. Ücretli API/model çağrısı yoktur.

Yenileme betiği ve API anahtarı (varsa) bu depoya konmaz; anahtarlar yalnız depo gizli değişkenlerinde tutulur.
