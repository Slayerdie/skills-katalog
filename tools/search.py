#!/usr/bin/env python3
"""Katalogda ihtiyaca göre beceri/prompt arar (yerel, ağ yok, kurulum yapmaz).
Kullanım: python3 tools/search.py "ihtiyaç cümlesi" [--top 10] [--kind skill|prompt] [--min-installs 100]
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
    a = ap.parse_args(argv)
    for s, r in search(a.query, a.kind, a.top, a.min_installs):
        if a.kind == "skill": print(f"{s:5.1f} | {r['installs']:>6} | {r['name']} | {r['source']} | https://www.skills.sh/{r['id']}")
        else: print(f"{s:5.1f} | {r['name']} | {r['source']} | {r['description'][:120]}")
if __name__ == "__main__": main()
