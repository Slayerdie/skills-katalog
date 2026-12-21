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

---

## tt-a1i/archify — 21.12.2026

- **Kaynak:** https://github.com/tt-a1i/archify (v3.4.0, sabit commit `35b223035dc0f99287838ed3d51f9ac373877ffe`)
- **Amaç:** Kod deposundan veya dokümandan doğrulanmış, tek dosyalı etkileşimli HTML mimari diyagram (10 tür) ve statik kod analizi (döngüsel bağımlılık, sıkı bağlanma, karmaşık fonksiyon, PR mimari farkı). Ajanlara skill olarak çalışır.
- **Kapsam:** Python, TS/JS, Java, Go, Rust, C/C++ analizi; Node ≥ 18.
- **Sınırlar:** Bulgular statik kanıttır, kesin hata değildir; diyagram JSON'unu ajan yazar.
- **Maliyet:** 0. Ücretli API yok.
- **Güvenlik:** Ağ izi yalnız güncelleme kontrolü (archify.si; `ARCHIFY_UPDATE_CHECK_DISABLED=1` ile kapanır) ve PR içe aktarımında api.github.com. Telemetri bulunmadı. Üretilen HTML'de dış betik yok.
- **Lisans:** Apache-2.0 (code-analysis modülü MIT).
- **Uyum:** Yüksek (idealist-platform: servis/OPS/site kodu), orta (bist-tarama), ilgisiz (Hayat Kimya, 3B).
- **Test kanıtı:** Ağsız (`unshare -rn`): mini Python örneği 0,9 sn; idealist-platform Python 610 dosya 7,8 sn (528 bulgu: 0 hata, 222 uyarı, 306 bilgi), JS/TS 174 dosya 4,1 sn (381 bulgu: 0 hata, 130 uyarı, 251 bilgi).
- **Doğrulanamayanlar:** Ajan ile JSON mimari diyagram kalitesi; tarayıcıda görsel inceleme; Windows/macOS davranışı.
- **Karar:** ✅ İsteğe bağlı araç olarak entegre (sabit sürüm). Kurulum: idealist-platform `tools/archify/kur.sh`.
