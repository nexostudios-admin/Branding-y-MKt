/* Crea o actualiza un usuario del panel.
   Uso: npm run admin:crear -- email@dominio.com "Nombre" [admin|staff]
   La contraseña se pide por la variable ADMIN_PASSWORD (para no dejarla en el historial). */
import bcrypt from 'bcryptjs';
import { eq, sql as s } from 'drizzle-orm';
import { db, schema, sql } from './conexion.mts';

const [email, nombre = 'Administrador', rol = 'admin'] = process.argv.slice(2);
const pass = process.env.ADMIN_PASSWORD;
if (!email || !pass) {
  console.error('Uso: ADMIN_PASSWORD="clave-segura" npm run admin:crear -- email@dominio.com "Nombre" [admin|staff]');
  process.exit(1);
}
if (pass.length < 10) { console.error('La contraseña debe tener al menos 10 caracteres.'); process.exit(1); }
if (rol !== 'admin' && rol !== 'staff') { console.error('El rol debe ser admin o staff.'); process.exit(1); }
const hash = await bcrypt.hash(pass, 12);
const existe = await db.query.adminUsers.findFirst({ where: eq(s`lower(${schema.adminUsers.email})`, email.toLowerCase()) });
if (existe) await db.update(schema.adminUsers).set({ passwordHash: hash, name: nombre, role: rol, active: true }).where(eq(schema.adminUsers.id, existe.id));
else await db.insert(schema.adminUsers).values({ email: email.toLowerCase(), name: nombre, passwordHash: hash, role: rol });
console.log(`✓ Usuario ${email} (${rol}) ${existe ? 'actualizado' : 'creado'}`);
await sql.end();
