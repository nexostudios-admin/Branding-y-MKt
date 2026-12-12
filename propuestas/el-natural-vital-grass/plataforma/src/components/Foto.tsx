import fs from "node:fs";
import path from "node:path";

/**
 * Imagen optimizada (WebP en varios anchos, generada por scripts/imagenes.py).
 * Lee las medidas reales para reservar el espacio y evitar saltos de diseño (CLS).
 */
const DIR = path.join(process.cwd(), "public/img/fotos");

function variantes(nombre: string) {
  return fs
    .readdirSync(DIR)
    .map((f) => f.match(new RegExp(`^${nombre}-(\\d+)\\.webp$`)))
    .filter(Boolean)
    .map((m) => Number(m![1]))
    .sort((a, b) => a - b);
}

// Proporciones de los originales (ancho / alto)
const PROP: Record<string, number> = {
  botella: 1156 / 1361, brillo: 1520 / 1320, caja: 880 / 1236, cartel: 1372 / 796, gorra: 1044 / 608,
  kit: 1207 / 1303, local: 1600 / 966, sachet: 944 / 1236, tag: 876 / 608, tarjetas: 1148 / 608, tote: 1600 / 558,
};

export default function Foto({ nombre, alt, sizes = "100vw", prioridad = false, className }: {
  nombre: string; alt: string; sizes?: string; prioridad?: boolean; className?: string;
}) {
  const anchos = variantes(nombre);
  if (!anchos.length) throw new Error(`Foto "${nombre}" no existe en public/img/fotos`);
  const max = anchos.at(-1)!;
  return (
    <img
      src={`/img/fotos/${nombre}-${max}.webp`}
      srcSet={anchos.map((w) => `/img/fotos/${nombre}-${w}.webp ${w}w`).join(", ")}
      sizes={sizes}
      width={max}
      height={Math.round(max / (PROP[nombre] ?? 1))}
      alt={alt}
      loading={prioridad ? "eager" : "lazy"}
      fetchPriority={prioridad ? "high" : undefined}
      decoding="async"
      className={className}
    />
  );
}
