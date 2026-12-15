/**
 * Capa de contenido. Todo el contenido editable vive en src/content
 * (JSON y Markdown) y se lee en el build. El panel /admin edita esos mismos archivos.
 * Agregar un producto o un artículo = agregar un archivo; no hace falta tocar código.
 */
import fs from "node:fs";
import path from "node:path";
import matter from "gray-matter";
import { marked } from "marked";
import sitioJson from "@/content/sitio.json";
import categoriasJson from "@/content/categorias.json";
import preguntasJson from "@/content/preguntas.json";

const RAIZ = path.join(process.cwd(), "src/content");

export const sitio = sitioJson;
export type Sitio = typeof sitioJson;

export type Categoria = { slug: string; nombre: string; descripcion: string };
export const categorias: Categoria[] = categoriasJson;

export type Disponibilidad = "disponible" | "sin-stock" | "a-confirmar" | "proximamente";

export type Producto = {
  slug: string;
  nombre: string;
  marca: string;
  categoria: string;
  orden: number;
  resumen: string;
  descripcion: string;
  foto: string;
  contenido: string; // "" = a confirmar
  ingredientes: string;
  consumo: string;
  conservacion: string;
  precio: number | null; // null = a confirmar
  moneda: string;
  disponibilidad: Disponibilidad;
  libertyUrl: string; // "" = sin enlace todavía
  nutricion: "referencia" | "propia";
};

function leerJson<T>(dir: string): T[] {
  const d = path.join(RAIZ, dir);
  return fs
    .readdirSync(d)
    .filter((f) => f.endsWith(".json"))
    .map((f) => JSON.parse(fs.readFileSync(path.join(d, f), "utf8")) as T);
}

const DISPONIBILIDADES: Disponibilidad[] = ["disponible", "sin-stock", "a-confirmar", "proximamente"];

function validarProducto(p: Producto): Producto {
  const faltan = (["slug", "nombre", "categoria", "resumen", "foto"] as const).filter((k) => !p[k]);
  if (faltan.length) throw new Error(`Producto "${p.slug || "?"}": faltan ${faltan.join(", ")}`);
  if (!categorias.some((c) => c.slug === p.categoria)) throw new Error(`Producto "${p.slug}": categoría desconocida "${p.categoria}"`);
  if (!DISPONIBILIDADES.includes(p.disponibilidad)) throw new Error(`Producto "${p.slug}": disponibilidad inválida`);
  if (p.libertyUrl && !/^https:\/\/(www\.)?libertyclub\.io\//.test(p.libertyUrl)) throw new Error(`Producto "${p.slug}": libertyUrl debe ser de libertyclub.io`);
  return p;
}

export function productos(): Producto[] {
  return leerJson<Producto>("productos").map(validarProducto).sort((a, b) => a.orden - b.orden);
}

export function producto(slug: string) {
  return productos().find((p) => p.slug === slug);
}

export const etiquetaDisponibilidad: Record<Disponibilidad, string> = {
  disponible: "Disponible",
  "sin-stock": "Sin stock por ahora",
  "a-confirmar": "Stock a confirmar por mensaje",
  proximamente: "Próximamente",
};

export function precioTexto(p: Producto) {
  if (p.precio == null) return "Precio a confirmar";
  return new Intl.NumberFormat("es-AR", { style: "currency", currency: p.moneda, maximumFractionDigits: 0 }).format(p.precio);
}

/* ---------- Centro de conocimiento ---------- */

export type Evidencia = "cientifica" | "preliminar" | "experiencia" | "institucional";
export type TipoNota = "articulo" | "guia" | "receta" | "historia" | "investigacion" | "entrevista" | "video" | "novedad";

export const evidencias: Record<Evidencia, { nombre: string; explica: string }> = {
  cientifica: { nombre: "Evidencia científica", explica: "Basado en estudios publicados, citados al pie." },
  preliminar: { nombre: "Evidencia preliminar", explica: "Estudios pequeños, de laboratorio o en animales. No alcanzan para prometer efectos." },
  experiencia: { nombre: "Experiencia de uso", explica: "Cómo lo toman las personas. No es un resultado de salud." },
  institucional: { nombre: "Institucional", explica: "Lo que hacemos y cómo lo hacemos en El Natural." },
};

export const tiposNota: Record<TipoNota, string> = {
  articulo: "Artículo",
  guia: "Guía",
  receta: "Receta",
  historia: "Historia",
  investigacion: "Investigación",
  entrevista: "Entrevista",
  video: "Video",
  novedad: "Novedad",
};

export type Nota = {
  slug: string;
  titulo: string;
  resumen: string;
  tipo: TipoNota;
  evidencia: Evidencia;
  fecha: string;
  revisado: string;
  orden: number;
  fuentes: { titulo: string; url: string }[];
  html: string;
  minutos: number;
};

const fechaIso = (v: unknown) => (v instanceof Date ? v.toISOString().slice(0, 10) : String(v ?? ""));

export function notas(): Nota[] {
  const d = path.join(RAIZ, "conocimiento");
  return fs
    .readdirSync(d)
    .filter((f) => f.endsWith(".md"))
    .map((f) => {
      const { data, content } = matter(fs.readFileSync(path.join(d, f), "utf8"));
      const slug = f.replace(/\.md$/, "");
      if (!data.titulo || !(data.evidencia in evidencias) || !(data.tipo in tiposNota))
        throw new Error(`Nota "${slug}": falta título o tipo/evidencia inválidos`);
      const palabras = content.split(/\s+/).length;
      return {
        slug,
        titulo: data.titulo,
        resumen: data.resumen ?? "",
        tipo: data.tipo,
        evidencia: data.evidencia,
        fecha: fechaIso(data.fecha),
        revisado: fechaIso(data.revisado ?? data.fecha),
        orden: Number(data.orden ?? 99),
        fuentes: data.fuentes ?? [],
        html: marked.parse(content, { async: false }) as string,
        minutos: Math.max(1, Math.round(palabras / 200)),
      } satisfies Nota;
    })
    .sort((a, b) => a.orden - b.orden);
}

export function nota(slug: string) {
  return notas().find((n) => n.slug === slug);
}

export type Pregunta = { p: string; r: string };
export const preguntas: Pregunta[] = preguntasJson;

/* ---------- Enlaces de compra ---------- */

export function enlaceWhatsApp(texto?: string) {
  const n = sitio.whatsapp.numero.replace(/\D/g, "");
  const msg = encodeURIComponent(texto ?? sitio.whatsapp.mensajeBase);
  // Sin número cargado, el pedido va por mensaje directo de Instagram.
  return n ? `https://wa.me/${n}?text=${msg}` : `https://ig.me/m/${sitio.instagram.usuario}`;
}
export const canalPedido = () => (sitio.whatsapp.numero ? "WhatsApp" : "Instagram");
/** Número para mostrar y para enlaces tel: (solo dígitos con +). */
export const telefono = () => sitio.whatsapp.numero;
export const telefonoTel = () => (sitio.whatsapp.numero ? `+${sitio.whatsapp.numero.replace(/\D/g, "")}` : "");

export function fechaLarga(iso: string) {
  const [y, m, d] = iso.split("-").map(Number);
  return new Date(Date.UTC(y, m - 1, d)).toLocaleDateString("es-AR", { day: "numeric", month: "long", year: "numeric", timeZone: "UTC" });
}
