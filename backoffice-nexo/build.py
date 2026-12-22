#!/usr/bin/env python3
"""Arma index.html (un solo archivo) desde fuente.html + estilo.css + app.js + logos.json."""
import pathlib
d = pathlib.Path(__file__).parent
r = lambda f: (d / f).read_text(encoding="utf-8")
app = r("app.js").replace("/*LOGOS*/{}", r("logos.json"))
(d / "index.html").write_text(r("fuente.html").replace("/*ESTILO*/", r("estilo.css")).replace("/*APP*/", app), encoding="utf-8")
print("index.html", (d / "index.html").stat().st_size // 1024, "KB")
