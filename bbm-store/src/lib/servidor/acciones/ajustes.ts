'use server';
import bcrypt from 'bcryptjs';
import { revalidatePath, revalidateTag } from 'next/cache';
import { and, eq, ne, sql } from 'drizzle-orm';
import { z } from 'zod';
import { db, schema } from '@/db';
import { autorizar, ErrorPermisos } from '@/lib/servidor/auth';
import { ajustesSchema, type Ajustes } from '@/lib/ajustes';

type Res = { ok?: boolean; error?: string };

export async function guardarAjustes(a: Ajustes): Promise<Res> {
  try {
    await autorizar('admin');
    const r = ajustesSchema.safeParse(a);
    if (!r.success) {
      const i = r.error.issues[0];
      const campo = String(i.path[0] ?? '');
      const nombres: Record<string, string> = { whatsapp: 'WhatsApp (solo números, con código de país: 549…)', email: 'Email', instagram: 'Instagram (enlace completo)', facebook: 'Facebook (enlace completo)', tiktok: 'TikTok (enlace completo)', googleAnalyticsId: 'Google Analytics (G-XXXX)', metaPixelId: 'Meta Pixel (solo números)', metodosEntrega: 'Modalidades de entrega' };
      return { error: `Revisá el campo ${nombres[campo] ?? campo}.` };
    }
    const ids = r.data.metodosEntrega.map((m) => m.id);
    if (new Set(ids).size !== ids.length) return { error: 'Dos modalidades de entrega tienen el mismo identificador.' };
    await db.insert(schema.storeSettings).values({ id: 1, data: r.data }).onConflictDoUpdate({ target: schema.storeSettings.id, set: { data: r.data, updatedAt: new Date() } });
    revalidateTag('ajustes'); revalidatePath('/', 'layout');
    return { ok: true };
  } catch (e) {
    if (e instanceof ErrorPermisos) return { error: e.message };
    console.error(e);
    return { error: 'No se pudo guardar la configuración.' };
  }
}

/* ---------- Usuarios del panel ---------- */
const usuarioSchema = z.object({
  email: z.string().trim().toLowerCase().email('Email inválido'),
  name: z.string().trim().min(2, 'Ingresá el nombre').max(120),
  role: z.enum(['admin', 'staff']),
  clave: z.string().min(10, 'La contraseña debe tener al menos 10 caracteres').max(200),
});

export async function crearUsuario(_: Res, form: FormData): Promise<Res> {
  try {
    await autorizar('admin');
    const r = usuarioSchema.safeParse(Object.fromEntries(form));
    if (!r.success) return { error: r.error.issues[0].message };
    const existe = await db.query.adminUsers.findFirst({ where: eq(sql`lower(${schema.adminUsers.email})`, r.data.email) });
    if (existe) return { error: 'Ya existe un usuario con ese email.' };
    await db.insert(schema.adminUsers).values({ email: r.data.email, name: r.data.name, role: r.data.role, passwordHash: await bcrypt.hash(r.data.clave, 12) });
    revalidatePath('/admin/usuarios');
    return { ok: true };
  } catch (e) {
    if (e instanceof ErrorPermisos) return { error: e.message };
    console.error(e);
    return { error: 'No se pudo crear el usuario.' };
  }
}

export async function cambiarClave(_: Res, form: FormData): Promise<Res> {
  try {
    const s = await autorizar();
    const id = Number(form.get('id'));
    if (id !== s.uid && s.rol !== 'admin') return { error: 'Solo podés cambiar tu propia contraseña.' };
    const clave = String(form.get('clave') ?? '');
    if (clave.length < 10) return { error: 'La contraseña debe tener al menos 10 caracteres.' };
    await db.update(schema.adminUsers).set({ passwordHash: await bcrypt.hash(clave, 12) }).where(eq(schema.adminUsers.id, id));
    return { ok: true };
  } catch (e) {
    return { error: e instanceof ErrorPermisos ? e.message : 'No se pudo cambiar la contraseña.' };
  }
}

export async function actualizarUsuario(id: number, cambios: { active?: boolean; role?: 'admin' | 'staff' }): Promise<Res> {
  try {
    const s = await autorizar('admin');
    if (id === s.uid) return { error: 'No podés cambiar tu propio rol ni desactivarte.' };
    if (cambios.active === false || cambios.role === 'staff') {
      const [{ n }] = await db.select({ n: sql<number>`count(*)::int` }).from(schema.adminUsers).where(and(eq(schema.adminUsers.role, 'admin'), eq(schema.adminUsers.active, true), ne(schema.adminUsers.id, id)));
      if (n === 0) return { error: 'Tiene que quedar al menos un administrador activo.' };
    }
    await db.update(schema.adminUsers).set(cambios).where(eq(schema.adminUsers.id, id));
    revalidatePath('/admin/usuarios');
    return { ok: true };
  } catch (e) {
    return { error: e instanceof ErrorPermisos ? e.message : 'No se pudo actualizar.' };
  }
}

export async function eliminarUsuario(id: number): Promise<Res> {
  try {
    const s = await autorizar('admin');
    if (id === s.uid) return { error: 'No podés eliminar tu propio usuario.' };
    const [{ n }] = await db.select({ n: sql<number>`count(*)::int` }).from(schema.adminUsers).where(and(eq(schema.adminUsers.role, 'admin'), eq(schema.adminUsers.active, true), ne(schema.adminUsers.id, id)));
    if (n === 0) return { error: 'Tiene que quedar al menos un administrador activo.' };
    await db.delete(schema.adminUsers).where(eq(schema.adminUsers.id, id));
    revalidatePath('/admin/usuarios');
    return { ok: true };
  } catch (e) {
    return { error: e instanceof ErrorPermisos ? e.message : 'No se pudo eliminar.' };
  }
}
