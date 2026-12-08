"""Une la base curada con los relevamientos por rubro y la geolocalización.
Uso: python3 build_prospectos.py [cache_geo.json]  →  escribe prospectos.json"""
import json, glob, re, sys, unicodedata, math, os
HERE = os.path.dirname(os.path.abspath(__file__))
D = os.path.join(HERE, "datos")
cache = json.load(open(sys.argv[1])) if len(sys.argv) > 1 and os.path.exists(sys.argv[1]) else {}
LAT0, LON0 = -34.5883735, -58.5393938  # Hipólito Yrigoyen 4716 (OpenStreetMap)

def norm(s):
    s = unicodedata.normalize("NFD", (s or "").lower())
    s = "".join(c for c in s if unicodedata.category(c) != "Mn")
    s = re.sub(r"\(.*?\)", " ", s)
    s = re.sub(r"\b(heladeria|helados|panaderia|confiteria|pizzeria|hamburgueseria|burgers?|rotiseria|distribuidora|de|bebidas|la|el|los|las|san martin|sm|oficial|y)\b", " ", s)
    return re.sub(r"[^a-z0-9]+", "", s)

def clean_loc(l):
    l = re.sub(r"\(.*?\)", "", l or "").split("/")[0].strip()
    return "San Martín" if l in ("", "General San Martín") else l

def geokey(dir, loc):
    if not dir or re.search(r"showroom|online|sin ", dir, re.I): return None
    d = re.sub(r"\(.*?\)", "", dir).split(";")[0].strip()
    d = re.sub(r",?\s*(San Martín|B1650.*)$", "", d).strip()
    l = re.sub(r"\(.*?\)", "", loc or "").split("/")[0].strip()
    l = "" if l in ("General San Martín", "San Martín", "") else l
    return d + "|" + l

def url(u, kind=""):
    u = (u or "").strip()
    if not u: return ""
    if kind == "tiktok" and not u.startswith("http"): return "https://www.tiktok.com/@" + u.lstrip("@")
    if not u.startswith("http"): u = "https://" + u
    return u.replace("http://", "https://")

def nseg(s):
    s = (s or "").lower().replace(".", "").replace(",", ".")
    m = re.search(r"(\d+(?:\.\d+)?)\s*(k|mil)?", s)
    if not m: return 0
    return float(m.group(1)) * (1000 if m.group(2) else 1)

COL = {
 "Heladería": ("Nostalgia {n}", "Una vez por mes la mesa vuelve a la infancia: helados, golosinas y postres de los 90. Ranking de sabores y potes de {n} en la mesa.", "Producto para la mesa y premio para el chat"),
 "Hamburguesería": ("La burger de la mesa", "Cada mes una burger de {n} lleva el nombre de un integrante, se presenta al aire y se vende ese mes en el local. La mesa la puntúa.", "Producto y promoción cruzada"),
 "Rotisería": ("La cena del domingo", "{n} manda la cena del programa: la mesa come en el tema principal y puntúa. Mención con el delivery del domingo a la noche.", "Producto para la mesa"),
 "Empanadas": ("El ranking de empanadas", "Docena de {n} en la mesa: carne cortada a cuchillo o picada, frita o al horno. El chat vota la mejor.", "Producto para la mesa"),
 "Distribuidora de bebidas": ("El brindis de {n}", "El brindis de las 22:54 lleva su nombre. Las bebidas de la mesa salen de {n} y se dice cómo pedir.", "Producto: bebidas para el programa"),
 "Vinoteca": ("El brindis de {n}", "El brindis de cierre con un vino o espumante elegido por {n}, que explica en un minuto por qué.", "Producto para el brindis"),
 "Cervecería artesanal": ("La birra de la mesa", "La mesa prueba la cerveza de {n} y la puntúa. Pinta del mes en el brindis de cierre.", "Producto para la mesa"),
 "Marca de ropa": ("Facha de domingo", "Un integrante se viste con {n} para el programa y se muestra el look en el cierre. Prenda como premio del juego.", "Ropa para la mesa y premio"),
 "Indumentaria": ("Facha de domingo", "Un integrante se viste en {n} para el programa y se muestra el look en el cierre. Prenda como premio del juego.", "Ropa para la mesa y premio"),
}
GRUPO = {"Heladería": "dulce", "Marca de ropa": "servicios", "Indumentaria": "servicios"}

def dist_of(lat, lon):
    kx = 111.32 * math.cos(math.radians(LAT0))
    return round(math.hypot((lon - LON0) * kx, (lat - LAT0) * 110.57), 1)

out, seen = [], {}
for p in json.load(open(os.path.join(D, "base-curada.json"))):
    p.setdefault("localidad", "San Martín"); p.setdefault("verificado", True)
    for k in ("fb", "tiktok", "wa", "email"): p.setdefault(k, "")
    p["distEst"] = p.get("dist")
    g = cache.get(geokey(p["dir"].split(",")[0], ""))
    if g: p.update(lat=round(g["lat"], 6), lon=round(g["lon"], 6), dist=dist_of(g["lat"], g["lon"]), distMed=True)
    else: p.update(lat=None, lon=None, distMed=False)
    out.append(p); seen[norm(p["nombre"])] = p

nuevos = sin_contacto = dup = 0
for f in sorted(glob.glob(os.path.join(D, "*.json"))):
    if f.endswith(("base-curada.json", "geo-cache.json")): continue
    for x in json.load(open(f)):
        n = (x.get("nombre") or "").strip()
        if not n: continue
        k = norm(n)
        dirx = (x.get("dir") or "").strip()
        if re.search(r"showroom|online", dirx, re.I): dirx = "Showroom u online"
        contacto = dict(ig=(x.get("ig") or "").strip(), fb=url(x.get("fb")), tiktok=url(x.get("tiktok"), "tiktok"), web=url(x.get("web")),
                        tel=(x.get("tel") or "").strip(), wa=(x.get("wa") or "").strip(), email=(x.get("email") or "").strip())
        if k in seen:
            dup += 1; p = seen[k]
            for c, v in contacto.items():
                if v and not p.get(c): p[c] = v
            for u in x.get("fuentes") or []:
                if u not in p["fuentes"]: p["fuentes"].append(u)
            continue
        if not (dirx or any(contacto.values())): sin_contacto += 1; continue
        rub = x.get("rubro") or ""
        col, desc, aporte = COL.get(rub, ("Columna a definir", "", ""))
        loc = clean_loc(x.get("localidad"))
        g = cache.get(geokey(dirx, x.get("localidad", "")) or "")
        lat = lon = dist = None
        if g: lat, lon, dist = round(g["lat"], 6), round(g["lon"], 6), dist_of(g["lat"], g["lon"])
        seg = (x.get("seguidores") or "").strip()
        nota = (x.get("nota") or "").strip()
        cadena = "cadena" in (nota + " " + rub).lower()
        ver = bool(x.get("verificado"))
        tiene = contacto["ig"] or contacto["tel"] or contacto["wa"]
        if cadena: pri = "C"
        elif ver and tiene and (nseg(seg) >= 10000 or (dist is not None and dist <= 1.5)): pri = "A"
        elif ver or (contacto["ig"] and (contacto["tel"] or contacto["wa"] or dirx)): pri = "B"
        else: pri = "C"
        idx = re.sub(r"[^a-z0-9]", "", k)[:24] or "x"
        pid = idx; i = 2
        while any(o["id"] == pid for o in out): pid = f"{idx}{i}"; i += 1
        p = dict(id=pid, nombre=n, rubro=rub, grupo=GRUPO.get(rub, "comida"), dir=dirx, localidad=loc, dist=dist, distMed=dist is not None,
                 lat=lat, lon=lon, prioridad=pri, seg=seg, nota=nota + (" Es una cadena: se decide en la marca, no en el local." if cadena and "cadena" not in nota.lower() else ""),
                 col=col.format(n=n), desc=desc.format(n=n), aporte=aporte, nivel="Columna del mes" if pri == "A" else "Domingo de prueba",
                 fuentes=[u for u in (x.get("fuentes") or []) if isinstance(u, str)], verificado=ver, **contacto)
        out.append(p); seen[k] = p; nuevos += 1

json.dump(out, open(os.path.join(HERE, "prospectos.json"), "w"), ensure_ascii=False, separators=(",", ":"))
from collections import Counter
print(f"total {len(out)} · nuevos {nuevos} · duplicados unidos {dup} · descartados sin contacto {sin_contacto}")
print("con ubicación", sum(1 for p in out if p["lat"] is not None), "· prioridad", Counter(p["prioridad"] for p in out))
print("rubros", Counter(p["rubro"] for p in out).most_common())
