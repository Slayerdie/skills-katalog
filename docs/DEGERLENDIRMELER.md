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

---

## Toplu değerlendirme: "Claude'a kurulacak 100 şey" — 30.12.2026

- **Kaynak:** Instagram @talhabeylen gönderisi (yalnız ad listesi). Gönderide bağlantı yoktu; adlar resmî Claude eklenti pazarı ve GitHub üzerinden kaynak depolara eşlendi. İki adın (Meta Ads, Google Workspace) açık deposu eşlenmedi.
- **Yöntem:** Kaynak depolar sabit commit ile indirildi. Hepsinde otomatik ölçüm yapıldı: lisans, istenen anahtarlar, uzak servis, kanca ve betik sayısı. Yaklaşık 30 yetenek metni kısmen veya tamamen elle okundu. Kullanılabilir listesindeki yeteneklerin bütün dosyalarında riskli komut araması yapıldı.
- **Karar anahtarı:** `KULLANILABILIR` kapılardan geçti, iş çıkınca kaynaktan okunur · `ARSIV` uygun lisanslı, koşulu doğunca yeniden bakılır · `ELENDI` hesap/altyapı ister, lisansı uygun değil, yerelde karşılığı var veya kullanılacağı iş yok.
- **Sonuç:** 100 araçtan 2'si kullanımda, 31'i arşivde, 67'si elendi. Ayrıca bu depoların içinden 10 yetenek kullanılabilir listesine alındı.
- **Makinece okunur kayıt:** `index/degerlendirilenler.jsonl` (elenenlerin nedeni dahil 110 kayıt).

| Kullanılabilir | Lisans | Ne zaman |
|---|---|---|
| [Semgrep](https://github.com/semgrep/skills/tree/68177b8830f96cd9d10dacbb14dde2566360503d) | Semgrep-Rules-1.0 | Araç kullanılıyor. Hazır kural ve metinlerin lisansı kısıtlı: kendi kurallarımız yazıldı |
| [DuckDB](https://github.com/duckdb/duckdb-skills/tree/44dfbbb414e54187964a2212eae28495f6ae21d9/skills/query) | MIT | Yerel CSV, JSON, Parquet sorgusu; özgün metinle yeteneğe çevrildi ve sınandı |
| [release-it](https://github.com/wondelai/skills/tree/5702729f134fbaeb290d59ef438f561826affcb1/release-it) | MIT | Zaman aşımı, yeniden deneme, sağlık kontrolü ve kesintisiz devreye alma; servis ve iş akışı arızalarında |
| [working-with-legacy-code](https://github.com/wondelai/skills/tree/5702729f134fbaeb290d59ef438f561826affcb1/working-with-legacy-code) | MIT | Testi olmayan kodu davranışını sabitleyerek değiştirmek |
| [ddia-systems](https://github.com/wondelai/skills/tree/5702729f134fbaeb290d59ef438f561826affcb1/ddia-systems) | MIT | Büyüyen veri dosyası, veritabanı seçimi ve kaynaklar arası tutarlılık |
| [high-perf-browser](https://github.com/wondelai/skills/tree/5702729f134fbaeb290d59ef438f561826affcb1/high-perf-browser) | MIT | Yavaş sayfa, önbellek ve Core Web Vitals |
| [harness-audit](https://github.com/wondelai/skills/tree/5702729f134fbaeb290d59ef438f561826affcb1/harness-audit) | MIT | CLAUDE.md, kanca, izin ve ajan güvenliği denetimi. `npx @wondelai/harness-audit` ÇALIŞTIRILMAZ: sabitlenmemiş paket indirir |
| [claude-md-improver](https://github.com/anthropics/claude-plugins-official/tree/c9308d8f85c0dd11919e9c9620743e5246980241/plugins/claude-md-management/skills/claude-md-improver) | Apache-2.0 | Proje talimat dosyalarını puanlayıp sadeleştirme; yazmadan önce onay |
| [database-reliability-engineer](https://github.com/msitarzewski/agency-agents/tree/fd23acfd643df79c208da537d94a2ba7afc1fe6a/engineering/engineering-database-reliability-engineer.md) | MIT | Yedek, geri yükleme provası ve güvenli şema değişikliği |
| [statistician](https://github.com/msitarzewski/agency-agents/tree/fd23acfd643df79c208da537d94a2ba7afc1fe6a/academic/academic-statistician.md) | MIT | Ölçüm sonucunun ne kadar güvenilir olduğunu sınama; örneklem ve karşılaştırma hataları |
| [seo-technical](https://github.com/AgriciDaniel/claude-seo/tree/63e1a5905c709e2149f0143d6c29b67892baa140/skills/seo-technical) | MIT | Site genel yayına çıkmadan teknik SEO kontrol listesi. Paketin betikleri kurulmaz |
| [seo-schema](https://github.com/AgriciDaniel/claude-seo/tree/63e1a5905c709e2149f0143d6c29b67892baa140/skills/seo-schema) | MIT | Yapısal veri (JSON-LD) yazımı ve denetimi. Paketin betikleri kurulmaz |

**Arşiv:** Hook Generator, Content Matrix, Post Writer, Profile Optimizer, Voice Builder, Post Scorer, Google Analytics, Search Console, Claude SEO, GEO SEO, Claude Blog, Programmatic SEO, A/B Testing, Negotiation, Interview Prep, Financials, Process Doc, NDA Triage, Plugin Dev, Carbone, Redis, Grafana, Mapbox, GrowthBook, MLflow, Agency Agents, Mom Test, Lean Startup, StoryBrand, Jobs to be Done, Öğreten Mod.

**Elenen:** Reels Scripting, Hook Steal Engine, Thumbnail, Caption Generator, Clip Pipeline, Pinned Comment, Newsletter, Meta Ads, Google Ads, Claude Ads, DataForSEO, Link Building, Popups, Twenty, Amazon Satıcı, Stripe, Clay, Cold Email, $100M Offers, Lusha, ZoomInfo, PayPal, Shippo, Influence, Google Workspace, Zoom, Contract Review, Status Report, Draft Offer, Müşteri Yanıtı, QuickBooks, Circleback, n8n MCP, n8n Skills, Activepieces, Composio, Twilio, Synthflow, Bright Data, You.com, Nimble, Zyte, Val Town, Render, Railway, Neon, Prisma, Sanity, Laravel, GitLab, Datadog, Azure, Appwrite, Amplitude, BigQuery, Looker, Fullstory, ClickHouse, Databricks, LogRocket, Pinecone, LLM Council, 100+ Subagents, Blue Ocean, Math Olympiad, Design Sprint, Marketing Council.

- **Doğrulanamayanlar:** Kullanılabilir listesindeki 10 yetenek gerçek bir işte denenmedi (DuckDB ve Semgrep denendi). Hesap isteyen servislerin fiyatları ve çalışması kontrol edilmedi. Kararlar bu kataloğu kullanan projelerin ihtiyacına göredir; elenen araçların kalitesi hakkında yargı değildir.
- **Karar:** İçerik kopyalanmadı; yalnız bağlantı, sabit commit ve karar notu tutulur. Kurulum yapılmadı.
