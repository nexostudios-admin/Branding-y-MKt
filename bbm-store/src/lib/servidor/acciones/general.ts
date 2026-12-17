'use server';
import { revalidatePath, revalidateTag } from 'next/cache';
import { eq } from 'drizzle-orm';
import { db, schema } from '@/db';
import { autorizar } from '@/lib/servidor/auth';

export async function borrarDemo() {
  await autorizar('admin');
  await db.delete(schema.products).where(eq(schema.products.isDemo, true));
  revalidateTag('catalogo');
  revalidatePath('/admin');
}
