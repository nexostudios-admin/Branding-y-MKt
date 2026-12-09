# -*- coding: utf-8 -*-
# Genera index.html: Manual de identidad Sebastián Molina (páginas A4 verticales)
import os
from pages1 import P1
from pages2 import P2
from pages3 import P3
from common import CSS, HEAD_FONTS, SEARCH

pages = P1 + P2 + P3
total = len(pages)
out = []
for i, (cls, body, name) in enumerate(pages, 1):
    foot = '' if i == 1 or i == total else f'<div class="pf"><span>Sebastián Molina · Manual de identidad</span><span>{name}</span><span>{i:02d}</span></div>'
    out.append(f'<section class="pg {cls}">{body}{foot}</section>')

html = f'''<!DOCTYPE html>
<html lang="es"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Sebastián Molina — Manual de identidad</title>
<meta name="claude:search" content="{SEARCH}">
{HEAD_FONTS}
<style>{CSS}</style></head>
<body>
{''.join(out)}
<script>{{const f=()=>{{const z=Math.min(1,(window.innerWidth-24)/794);document.querySelectorAll('.pg').forEach(p=>p.style.zoom=z)}};if(!window.matchMedia('print').matches){{f();addEventListener('resize',f)}}}}</script>
</body></html>'''
open('index.html', 'w').write(html)
print(total, 'páginas')
