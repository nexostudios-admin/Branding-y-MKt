import { PaginaCabeza } from "./Piezas";

export default function Legal({ titulo, actualizado, children }: { titulo: string; actualizado: string; children: React.ReactNode }) {
  return (
    <>
      <PaginaCabeza migas={[{ texto: titulo }]} titulo={titulo} lead={`Última actualización: ${actualizado}.`} />
      <section className="banda"><div className="wrap" style={{ maxWidth: 940 }}><div className="prosa">{children}</div>
        <p className="aviso" style={{ marginTop: 36, maxWidth: "42rem" }}>Borrador para revisión legal: los datos del responsable (razón social, CUIT, domicilio y e-mail) se completan cuando El Natural los confirme.</p>
      </div></section>
    </>
  );
}
