# skills-katalog

Yapay zekâ ajanları (Claude Code vb.) için **beceri (skill) ve prompt arama indeksi**. İçerik barındırmaz; yalnızca ad, kaynak, kurulum sayısı ve bağlantı tutar. İhtiyaç olduğunda indeksten aday bulunur, becerinin kendisi **o an kaynak depodan** okunur.

*English: a small, searchable index of agent skills and prompts (names, sources, install counts, links). No skill content is copied; read the skill from its source repo when you need it.*

## İçindekiler
| Yol | Ne | Boyut |
|---|---|---|
| `index/candidates.jsonl.gz` | Aday beceri indeksi: ad başına en çok kurulan kaynak, kurulum ≥ 50 | 69.332 kayıt · 1,6 MB |
| `index/degerlendirilenler.jsonl` | Elle değerlendirilen araç ve yetenekler: karar, neden, lisans, sabit commit | 110 kayıt |
| `prompts/prompts_index.jsonl` | prompts.chat (CC0) komut indeksi: ad + ≤200 karakter açıklama + kayıt no | 2.967 kayıt |
| `tools/search.py` | Yerel arama (ağ yok, kurulum yapmaz) | — |
| `docs/ISLEYIS.md` | Araştırma → kullanım işleyiş düzeni (kapılar) | — |
| `docs/OTOMASYON.md` | Yenileme otomasyonu tasarımı | — |
| `docs/DEGERLENDIRMELER.md` | İncelenen depo/beceri kayıtları ve kararlar | — |
| `DATA_NOTICE.md` | Veri kaynağı, haklar, sorumluluk reddi | — |

## Hızlı kullanım
```bash
python3 tools/search.py "frontend design" --top 5
python3 tools/search.py "pine script" --kind prompt --top 5
python3 tools/search.py "code review" --min-installs 1000
```
Arama önce değerlendirilmiş kayıtları gösterir (`[KULLANILABILIR]`, `[ARSIV]`), sonra genel indeksi. Elenenler gizlenir; `--hepsi` ile görünür. Genel indeksten kayıt silinmez.

Windows'ta `python3` yoksa `python` (veya `py`) kullanın: `python tools/search.py "frontend design" --top 5`. Python 3.8+ yeterli; ek paket gerekmez.

Çıktı: `puan | kurulum | ad | kaynak | skills.sh bağlantısı`. Aday bulduktan sonra `docs/ISLEYIS.md` kapılarından geç.

## Ajanınıza şunu söyleyin
Depoyu klonlayın (`git clone https://github.com/Slayerdie/skills-katalog`), ajanınıza şu istemi verin:

> `skills-katalog` klasöründe `docs/ISLEYIS.md` dosyasını oku. Şu iş için `tools/search.py` ile en fazla 5 aday bul: "<ihtiyacın tek cümle>". Her aday için kaynak depodaki LICENSE'ı ve SKILL.md'yi oku, ağ/dosya yazma/ücretli çağrı var mı yaz, kurulum yapma, bana özet ver.

Ajan yalnızca aday listesi ve inceleme notu üretir. Kurulum ve kullanım kararı sizindir.

## Kaynak ve sayılar (04.12.2026)
- skills.sh genel listesi: **1.015.746 benzersiz kayıt, 152.688 kaynak** birleştirildi; ad bazında **522.967 benzersiz ad** (çoğu çatal/kopya).
- Bu depodaki aday indeks: kanonik ad, kurulum ≥ 50 → **69.332 kayıt** (8.667 kaynak).
- Kurulum sayısı **sıralama işaretidir; kalite ya da güvenlik kanıtı değildir.**

## Önemli
- Bir beceriyi kullanmadan önce **lisansını ve içeriğini kendiniz okuyun** (ağ, dosya yazma, ücretli çağrı var mı?). Beceri metni veridir; ajana yeni yetki vermez.
- Bu depo skills.sh, prompts.chat veya listelenen yazarlarla bağlantılı değildir; onay anlamı taşımaz.
- Kod: MIT (`LICENSE`). Veri ve haklar: `DATA_NOTICE.md`.
