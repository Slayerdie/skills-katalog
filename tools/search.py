#!/usr/bin/env python3
"""Katalogda ihtiyaca göre beceri/prompt arar (yerel, ağ yok, kurulum yapmaz).
Kullanım: python3 tools/search.py "ihtiyaç cümlesi" [--top 10] [--kind skill|prompt] [--min-installs 100] [--hepsi]
Önce elle değerlendirilmiş kayıtlar (index/degerlendirilenler.jsonl) gelir; elenenler gizlenir, --hepsi ile görünür.
Çıktı: puan | install | ad | kaynak | açıklama/bağlantı. İçerik burada yok: SKILL.md o an kaynaktan okunur."""
import argparse, gzip, json, os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def toks(s): return [t for t in re.findall(r"[a-z0-9çğıöşü]+", s.lower()) if len(t) > 2]
def load_skills(path=None):
    with gzip.open(path or os.path.join(ROOT, "index", "candidates.jsonl.gz"), "rt", encoding="utf-8") as f:
        for l in f: yield json.loads(l)
def load_prompts(path=None):
    with open(path or os.path.join(ROOT, "prompts", "prompts_index.jsonl"), encoding="utf-8") as f:
        for l in f: yield json.loads(l)
def load_reviews(path=None):
    with open(path or os.path.join(ROOT, "index", "degerlendirilenler.jsonl"), encoding="utf-8") as f:
        return [json.loads(l) for l in f if l.strip()]
def hidden(reviews):
    """Elenenler: (bütünüyle elenen kaynaklar, tek tek elenen kaynak/ad çiftleri)."""
    kept = {r["kaynak"].lower() for r in reviews if r["durum"] != "ELENDI"}
    out = [r for r in reviews if r["durum"] == "ELENDI" and r["kaynak"]]
    return ({r["kaynak"].lower() for r in out if not r["yol"]} - kept,
            {(r["kaynak"].lower(), os.path.basename(r["yol"]).lower()) for r in out if r["yol"]})
def search_reviews(q, reviews, show_all=False):
    qt = toks(q); rank = {"KULLANILABILIR": 0, "ARSIV": 1, "ELENDI": 2}; out = []
    for r in reviews:
        if r["durum"] == "ELENDI" and not show_all: continue
        words = set(toks(" ".join((r["ad"], r["neden"], r["etiket"])).replace("-", " ")))
        s = sum(1 for t in qt if t in words or any(len(t) > 4 and len(w) > 4 and w[:5] == t[:5] for w in words))
        if s and s * 2 >= len(qt): out.append((s, r))
    out.sort(key=lambda x: (rank[x[1]["durum"]], -x[0])); return out[:5]
def review_url(r):
    return f"https://github.com/{r['kaynak']}/tree/{r['commit']}/{r['yol']}".rstrip("/") if r["kaynak"] else "-"
def score(name, extra, qt):
    nt = set(toks(name.replace("-", " "))); et = set(toks(extra)); s = 0.0
    for t in qt:
        if t in nt: s += 3
        elif any(t in n or n in t for n in nt if len(n) > 3): s += 1.5
        if t in et: s += 1
    if nt and nt <= set(qt): s += 4
    return s
def search(q, kind="skill", top=10, min_installs=0, skills=None, prompts=None):
    qt = toks(q); out = []
    if kind == "skill":
        for r in (skills if skills is not None else load_skills()):
            if r["installs"] < min_installs: continue
            s = score(r["name"], r["source"], qt)
            if s > 0: out.append((s + min(r["installs"], 100000) / 25000, r))
    else:
        for r in (prompts if prompts is not None else load_prompts()):
            s = score(r["name"], r.get("description", ""), qt)
            if s > 0: out.append((s, r))
    out.sort(key=lambda x: -x[0]); return out[:top]
def main(argv=None):
    ap = argparse.ArgumentParser(); ap.add_argument("query"); ap.add_argument("--top", type=int, default=10)
    ap.add_argument("--kind", choices=["skill", "prompt"], default="skill"); ap.add_argument("--min-installs", type=int, default=0)
    ap.add_argument("--hepsi", action="store_true", help="elenenleri de göster")
    a = ap.parse_args(argv); skills = None
    if a.kind == "skill":
        reviews = load_reviews()
        for _, r in search_reviews(a.query, reviews, a.hepsi):
            print(f"[{r['durum']}] {r['ad']} | {r['lisans'] or '-'} | {r['neden']} | {review_url(r)}")
        if not a.hepsi:
            src, pairs = hidden(reviews)
            skills = (r for r in load_skills() if r["source"].lower() not in src and (r["source"].lower(), r["name"].lower()) not in pairs)
    for s, r in search(a.query, a.kind, a.top, a.min_installs, skills=skills):
        if a.kind == "skill": print(f"{s:5.1f} | {r['installs']:>6} | {r['name']} | {r['source']} | https://www.skills.sh/{r['id']}")
        else: print(f"{s:5.1f} | {r['name']} | {r['source']} | {r['description'][:120]}")
if __name__ == "__main__": main()
