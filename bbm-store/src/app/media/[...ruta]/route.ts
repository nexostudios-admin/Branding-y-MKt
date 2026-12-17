import { readFile } from 'node:fs/promises';
import path from 'node:path';
import { CARPETA_UPLOADS } from '@/lib/servidor/almacenamiento';

/* Sirve las imágenes guardadas localmente (solo desarrollo o servidores con disco propio). */
export async function GET(_: Request, { params }: { params: Promise<{ ruta: string[] }> }) {
  const { ruta } = await params;
  const archivo = path.join(CARPETA_UPLOADS, ...ruta);
  if (!archivo.startsWith(CARPETA_UPLOADS + path.sep) || !archivo.endsWith('.webp')) return new Response('No encontrado', { status: 404 });
  try {
    const data = await readFile(archivo);
    return new Response(new Uint8Array(data), { headers: { 'Content-Type': 'image/webp', 'Cache-Control': 'public, max-age=31536000, immutable' } });
  } catch {
    return new Response('No encontrado', { status: 404 });
  }
}
