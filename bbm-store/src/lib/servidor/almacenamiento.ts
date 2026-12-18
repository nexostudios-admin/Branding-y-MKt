import 'server-only';
import { mkdir, writeFile, unlink } from 'node:fs/promises';
import path from 'node:path';
import { randomBytes } from 'node:crypto';
import sharp from 'sharp';

/* Fotos de productos, categorías y banners.
   - Producción: Supabase Storage (bucket público), si están SUPABASE_URL y SUPABASE_SERVICE_ROLE_KEY.
   - Desarrollo: carpeta local ./.uploads, servida por /media/[...ruta].
   Todas las imágenes se optimizan a WebP (máx. 1600 px) antes de guardarse. */

const BUCKET = process.env.SUPABASE_STORAGE_BUCKET || 'bbm-store';
const CARPETA_LOCAL = path.join(process.cwd(), '.uploads');
const TIPOS = new Set(['image/jpeg', 'image/png', 'image/webp', 'image/avif', 'image/gif']);
export const MAX_BYTES = 8 * 1024 * 1024;

const usarSupabase = () => Boolean((process.env.SUPABASE_URL || process.env.NEXT_PUBLIC_SUPABASE_URL) && process.env.SUPABASE_SERVICE_ROLE_KEY);

export type ImagenGuardada = { url: string; width: number; height: number };

export async function guardarImagen(archivo: File, carpeta: 'productos' | 'categorias' | 'banners'): Promise<ImagenGuardada> {
  if (!TIPOS.has(archivo.type)) throw new Error('Formato no admitido. Usá JPG, PNG, WebP o AVIF.');
  if (archivo.size > MAX_BYTES) throw new Error('La imagen supera los 8 MB.');
  const entrada = Buffer.from(await archivo.arrayBuffer());
  const { data, info } = await sharp(entrada).rotate()
    .resize({ width: 1600, height: 1600, fit: 'inside', withoutEnlargement: true })
    .webp({ quality: 82 }).toBuffer({ resolveWithObject: true });
  const nombre = `${carpeta}/${new Date().toISOString().slice(0, 7)}/${randomBytes(10).toString('hex')}.webp`;

  if (usarSupabase()) {
    const base = (process.env.SUPABASE_URL || process.env.NEXT_PUBLIC_SUPABASE_URL)!.replace(/\/$/, '');
    const r = await fetch(`${base}/storage/v1/object/${BUCKET}/${nombre}`, {
      method: 'POST',
      headers: {
        Authorization: `Bearer ${process.env.SUPABASE_SERVICE_ROLE_KEY}`,
        'Content-Type': 'image/webp',
        'Cache-Control': '31536000',
        'x-upsert': 'false',
      },
      body: new Uint8Array(data),
    });
    if (!r.ok) throw new Error(`No se pudo subir la imagen (Supabase ${r.status}): ${await r.text()}`);
    return { url: `${base}/storage/v1/object/public/${BUCKET}/${nombre}`, width: info.width, height: info.height };
  }

  const destino = path.join(CARPETA_LOCAL, nombre);
  await mkdir(path.dirname(destino), { recursive: true });
  await writeFile(destino, data);
  return { url: `/media/${nombre}`, width: info.width, height: info.height };
}

export async function borrarImagen(url: string) {
  try {
    if (url.startsWith('/media/')) {
      const rel = url.slice('/media/'.length);
      const destino = path.join(CARPETA_LOCAL, rel);
      if (destino.startsWith(CARPETA_LOCAL + path.sep)) await unlink(destino);
      return;
    }
    const marca = `/storage/v1/object/public/${BUCKET}/`;
    if (usarSupabase() && url.includes(marca)) {
      const base = (process.env.SUPABASE_URL || process.env.NEXT_PUBLIC_SUPABASE_URL)!.replace(/\/$/, '');
      await fetch(`${base}/storage/v1/object/${BUCKET}`, {
        method: 'DELETE',
        headers: { Authorization: `Bearer ${process.env.SUPABASE_SERVICE_ROLE_KEY}`, 'Content-Type': 'application/json' },
        body: JSON.stringify({ prefixes: [url.split(marca)[1]] }),
      });
    }
  } catch {
    /* Si el archivo ya no existe no es un error para el panel. */
  }
}

export const CARPETA_UPLOADS = CARPETA_LOCAL;
