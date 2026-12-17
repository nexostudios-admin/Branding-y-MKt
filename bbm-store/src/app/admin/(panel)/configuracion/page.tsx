import { Encabezado } from '@/components/admin/ui';
import { EditorAjustes } from '@/components/admin/EditorAjustes';
import { exigirSesion } from '@/lib/servidor/auth';
import { leerAjustes } from '@/lib/servidor/ajustes';

export const metadata = { title: 'Configuración' };

export default async function Configuracion() {
  await exigirSesion('admin');
  return (
    <>
      <Encabezado titulo="Configuración" bajada="Datos comerciales, WhatsApp, entregas y medición." />
      <EditorAjustes inicial={await leerAjustes()} />
    </>
  );
}
