-- Seguridad: la aplicación accede a la base solo desde el servidor (conexión directa).
-- En Supabase, las tablas del esquema public también quedan expuestas por la API REST
-- con la clave "anon". Activamos RLS sin políticas: nadie puede leer ni escribir por esa vía.
DO $$
DECLARE t text;
BEGIN
  FOREACH t IN ARRAY ARRAY['categories','products','product_images','product_variants','banners','coupons',
    'customers','orders','order_items','order_status_history','admin_users','store_settings'] LOOP
    EXECUTE format('ALTER TABLE public.%I ENABLE ROW LEVEL SECURITY', t);
    IF EXISTS (SELECT 1 FROM pg_roles WHERE rolname = 'anon') THEN
      EXECUTE format('REVOKE ALL ON public.%I FROM anon', t);
    END IF;
    IF EXISTS (SELECT 1 FROM pg_roles WHERE rolname = 'authenticated') THEN
      EXECUTE format('REVOKE ALL ON public.%I FROM authenticated', t);
    END IF;
  END LOOP;
END $$;
