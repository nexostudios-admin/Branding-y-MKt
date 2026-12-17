-- Extensiones para el buscador (acentos y tolerancia a errores de tipeo).
-- En Supabase ambas vienen disponibles; se crean en el esquema "extensions" si existe.
DO $$
BEGIN
  IF EXISTS (SELECT 1 FROM pg_namespace WHERE nspname = 'extensions') THEN
    CREATE EXTENSION IF NOT EXISTS unaccent WITH SCHEMA extensions;
    CREATE EXTENSION IF NOT EXISTS pg_trgm WITH SCHEMA extensions;
  ELSE
    CREATE EXTENSION IF NOT EXISTS unaccent;
    CREATE EXTENSION IF NOT EXISTS pg_trgm;
  END IF;
END $$;
--> statement-breakpoint
-- unaccent() no es IMMUTABLE; este envoltorio permite usarlo en índices.
CREATE OR REPLACE FUNCTION public.unaccent_imm(text) RETURNS text
LANGUAGE sql IMMUTABLE PARALLEL SAFE STRICT
SET search_path = public, extensions
AS $$ SELECT lower(unaccent('unaccent', $1)) $$;
