# Depo / beceri değerlendirme kayıtları

`docs/ISLEYIS.md` 8. adım: seçilen veya reddedilen her aday kısa notla burada tutulur.
Şablon: amaç · kapsam · sınırlar · maliyet · güvenlik · lisans · uyum · test kanıtı · doğrulanamayanlar · karar.

---

## LabDojo/LabDojo — 18.12.2026

- **Kaynak:** https://github.com/LabDojo/LabDojo (v0.1.0 Research Preview, son commit 17.12.2026)
- **Amaç:** Yapay zekâ ajanlarını eğitmek ve ölçmek için fabrika ölçeğinde ıslak laboratuvar (biyoloji/kimya) simülasyonu. Ajan CLI ile sanal cihaz ve robot kolları yönetir; arıza enjeksiyonu, paylaşılan simülasyon saati, numune soy kaydı, 3D panel.
- **Kapsam:** 98 cihaz/taşıma platformu, 554 CLI eylemi, 12 iş hücresi; Python API + yerel 3D panel (127.0.0.1:8765).
- **Sınırlar:** Gerçek cihazlarla uyum ölçülmüyor (kendi belgesi de söylüyor); resmî benchmark ve gizli görevler bu sürümde yok.
- **Maliyet:** 0. API anahtarı ve model indirme yok; zorunlu bağımlılık yok (Python ≥ 3.11). Görsel ekler isteğe bağlı.
- **Güvenlik:** Yerel çalışır, dış servis çağrısı görülmedi. Panel yalnız localhost'ta açılır.
- **Lisans:** Yazılım PolyForm Noncommercial 1.0.0; belgeler ve 3D varlıklar CC BY-NC 4.0. **Ticari kullanım yasak**, ayrı yazılı lisans gerekir.
- **Uyum:** Düşük. Alan (laboratuvar otomasyonu) bu kataloğu kullanan projelerin alanı (finans analizi, web, sunucu işletimi) ile örtüşmüyor. Yalnızca fikir düzeyinde örnek: ajan değerlendirmesinde arıza enjeksiyonu + gözlem/gerçek durum ayrımı + tekrar oynatma.
- **Test kanıtı:** Temiz venv'de `pip install .` → `labdojo --version` (0.1.0), `labdojo check` geçti (cli_guard, cli_core_split, cli_fingerprint, preview), `labdojo workcell` örneği hatasız JSON üretti.
- **Doğrulanamayanlar:** Simülasyonun fiziksel doğruluğu; 3D panel tarayıcıda açılmadı (sunucu ortamı).
- **Karar:** ❌ Entegre edilmedi. Yalnızca referans olarak kayıtlı. Ticari olmayan lisans nedeniyle gelir/bağış içeren projelerde kullanılmaz.
