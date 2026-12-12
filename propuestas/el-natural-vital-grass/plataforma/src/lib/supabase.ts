import { createClient, type SupabaseClient } from "@supabase/supabase-js";

/**
 * Cliente de Supabase para la comunidad. Solo corre en el navegador.
 * La clave "anon" es pública por diseño: la seguridad la dan las políticas por fila (supabase/esquema.sql).
 * Sin variables configuradas, la comunidad muestra su estado "en preparación" (no simula publicaciones).
 */
const URL = process.env.NEXT_PUBLIC_SUPABASE_URL ?? "";
const KEY = process.env.NEXT_PUBLIC_SUPABASE_ANON_KEY ?? "";
export const comunidadActiva = Boolean(URL && KEY);

let cliente: SupabaseClient | null = null;
export function sb() {
  if (!comunidadActiva) return null;
  cliente ??= createClient(URL, KEY);
  return cliente;
}

export const CATEGORIAS = [
  { id: "rituales", nombre: "Rituales y recetas" },
  { id: "cultivo", nombre: "Cultivo en casa" },
  { id: "preguntas", nombre: "Preguntas y respuestas" },
  { id: "experiencias", nombre: "Experiencias" },
  { id: "eventos", nombre: "Eventos" },
] as const;
