# -*- coding: utf-8 -*-
"""Cloudflare Pages icin yayin klasoru (dist) hazirlar. GitHub Pages workflow'u ile ayni dosyalari kopyalar."""
import os, shutil

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "dist")
EXCLUDE = {".git", ".github", "dist", "tools", "brand", "README.md", "node_modules", "analytics-worker", "apps", "functions"}

if os.path.exists(OUT):
    shutil.rmtree(OUT)
os.makedirs(OUT)
for name in sorted(os.listdir(ROOT)):
    if name in EXCLUDE:
        continue
    src = os.path.join(ROOT, name)
    dst = os.path.join(OUT, name)
    if os.path.isdir(src):
        shutil.copytree(src, dst)
    else:
        shutil.copy2(src, dst)
print("dist hazir:", sum(len(f) for _, _, f in os.walk(OUT)), "dosya")
