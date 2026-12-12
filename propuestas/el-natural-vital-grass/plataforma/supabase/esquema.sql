-- Comunidad El Natural × Vital Grass · base de datos (Supabase / Postgres)
-- Usuarios, perfiles con redes, publicaciones con fotos, videos y enlaces, comentarios, me gusta, reportes y moderación.
-- Se puede correr varias veces: crea lo que falta.

-- ---------- Perfiles ----------
create table if not exists public.perfiles (
  id uuid primary key references auth.users on delete cascade,
  nombre text not null default 'Miembro' check (char_length(nombre) between 1 and 60),
  usuario text unique check (usuario ~ '^[a-z0-9_.]{3,30}$'),
  bio text default '' check (char_length(bio) <= 400),
  avatar_url text default '',
  instagram text default '', tiktok text default '', youtube text default '', web text default '',
  rol text not null default 'miembro' check (rol in ('miembro', 'moderador', 'admin')),
  creado timestamptz not null default now()
);

create or replace function public.es_mod() returns boolean
language sql stable security definer set search_path = public as $$
  select exists (select 1 from perfiles where id = auth.uid() and rol in ('moderador', 'admin'));
$$;

-- Perfil automático al registrarse
create or replace function public.nuevo_usuario() returns trigger
language plpgsql security definer set search_path = public as $$
begin
  insert into perfiles (id, nombre)
  values (new.id, coalesce(nullif(left(new.raw_user_meta_data->>'nombre', 60), ''), split_part(new.email, '@', 1)))
  on conflict (id) do nothing;
  return new;
end $$;
drop trigger if exists al_registrarse on auth.users;
create trigger al_registrarse after insert on auth.users for each row execute function public.nuevo_usuario();

-- Nadie se cambia el rol a sí mismo (solo un admin)
create or replace function public.proteger_rol() returns trigger
language plpgsql security definer set search_path = public as $$
begin
  if new.rol is distinct from old.rol and not exists (select 1 from perfiles where id = auth.uid() and rol = 'admin') then
    new.rol := old.rol;
  end if;
  return new;
end $$;
drop trigger if exists proteger_rol on public.perfiles;
create trigger proteger_rol before update on public.perfiles for each row execute function public.proteger_rol();

-- ---------- Publicaciones ----------
create table if not exists public.publicaciones (
  id bigint generated always as identity primary key,
  autor uuid not null references public.perfiles on delete cascade default auth.uid(),
  categoria text not null check (categoria in ('rituales', 'cultivo', 'preguntas', 'experiencias', 'eventos')),
  titulo text not null check (char_length(titulo) between 3 and 120),
  texto text not null default '' check (char_length(texto) <= 5000),
  media jsonb not null default '[]',     -- [{tipo:'imagen'|'video', url, ruta}]
  enlaces jsonb not null default '[]',   -- ['https://www.instagram.com/p/...', 'https://youtu.be/...']
  estado text not null default 'publicado' check (estado in ('publicado', 'oculto')),
  fijado boolean not null default false,
  creado timestamptz not null default now(),
  editado timestamptz
);
create index if not exists publicaciones_creado on public.publicaciones (creado desc);

create table if not exists public.comentarios (
  id bigint generated always as identity primary key,
  publicacion bigint not null references public.publicaciones on delete cascade,
  autor uuid not null references public.perfiles on delete cascade default auth.uid(),
  texto text not null check (char_length(texto) between 1 and 2000),
  estado text not null default 'publicado' check (estado in ('publicado', 'oculto')),
  creado timestamptz not null default now()
);
create index if not exists comentarios_pub on public.comentarios (publicacion, creado);

create table if not exists public.me_gusta (
  publicacion bigint not null references public.publicaciones on delete cascade,
  usuario uuid not null references public.perfiles on delete cascade default auth.uid(),
  primary key (publicacion, usuario)
);

create table if not exists public.reportes (
  id bigint generated always as identity primary key,
  publicacion bigint references public.publicaciones on delete cascade,
  comentario bigint references public.comentarios on delete cascade,
  usuario uuid not null references public.perfiles on delete cascade default auth.uid(),
  motivo text not null check (char_length(motivo) between 3 and 500),
  resuelto boolean not null default false,
  creado timestamptz not null default now()
);

-- Vista del muro con autor y contadores
create or replace view public.muro with (security_invoker = on) as
select p.*, pf.nombre as autor_nombre, pf.usuario as autor_usuario, pf.avatar_url as autor_avatar, pf.rol as autor_rol,
  (select count(*) from public.me_gusta m where m.publicacion = p.id) as likes,
  (select count(*) from public.comentarios c where c.publicacion = p.id and c.estado = 'publicado') as respuestas
from public.publicaciones p join public.perfiles pf on pf.id = p.autor;

-- ---------- Seguridad por filas ----------
alter table public.perfiles enable row level security;
alter table public.publicaciones enable row level security;
alter table public.comentarios enable row level security;
alter table public.me_gusta enable row level security;
alter table public.reportes enable row level security;

drop policy if exists "perfiles visibles" on public.perfiles;
create policy "perfiles visibles" on public.perfiles for select using (true);
drop policy if exists "editar mi perfil" on public.perfiles;
create policy "editar mi perfil" on public.perfiles for update using (id = auth.uid() or public.es_mod());

drop policy if exists "ver publicaciones" on public.publicaciones;
create policy "ver publicaciones" on public.publicaciones for select using (estado = 'publicado' or autor = auth.uid() or public.es_mod());
drop policy if exists "publicar" on public.publicaciones;
create policy "publicar" on public.publicaciones for insert to authenticated with check (autor = auth.uid() and fijado = false and estado = 'publicado');
drop policy if exists "editar publicacion" on public.publicaciones;
create policy "editar publicacion" on public.publicaciones for update using (autor = auth.uid() or public.es_mod());
drop policy if exists "borrar publicacion" on public.publicaciones;
create policy "borrar publicacion" on public.publicaciones for delete using (autor = auth.uid() or public.es_mod());

-- Solo moderadores ocultan o fijan
create or replace function public.proteger_moderacion() returns trigger
language plpgsql security definer set search_path = public as $$
begin
  if not public.es_mod() then
    if tg_table_name = 'publicaciones' then new.fijado := old.fijado; end if;
    if new.estado is distinct from old.estado then new.estado := old.estado; end if;
  end if;
  return new;
end $$;
drop trigger if exists proteger_moderacion on public.publicaciones;
create trigger proteger_moderacion before update on public.publicaciones for each row execute function public.proteger_moderacion();
drop trigger if exists proteger_moderacion on public.comentarios;
create trigger proteger_moderacion before update on public.comentarios for each row execute function public.proteger_moderacion();

drop policy if exists "ver comentarios" on public.comentarios;
create policy "ver comentarios" on public.comentarios for select using (estado = 'publicado' or autor = auth.uid() or public.es_mod());
drop policy if exists "comentar" on public.comentarios;
create policy "comentar" on public.comentarios for insert to authenticated with check (autor = auth.uid() and estado = 'publicado');
drop policy if exists "editar comentario" on public.comentarios;
create policy "editar comentario" on public.comentarios for update using (autor = auth.uid() or public.es_mod());
drop policy if exists "borrar comentario" on public.comentarios;
create policy "borrar comentario" on public.comentarios for delete using (autor = auth.uid() or public.es_mod());

drop policy if exists "ver me gusta" on public.me_gusta;
create policy "ver me gusta" on public.me_gusta for select using (true);
drop policy if exists "dar me gusta" on public.me_gusta;
create policy "dar me gusta" on public.me_gusta for insert to authenticated with check (usuario = auth.uid());
drop policy if exists "quitar me gusta" on public.me_gusta;
create policy "quitar me gusta" on public.me_gusta for delete using (usuario = auth.uid());

drop policy if exists "reportar" on public.reportes;
create policy "reportar" on public.reportes for insert to authenticated with check (usuario = auth.uid());
drop policy if exists "ver reportes" on public.reportes;
create policy "ver reportes" on public.reportes for select using (public.es_mod());
drop policy if exists "resolver reportes" on public.reportes;
create policy "resolver reportes" on public.reportes for update using (public.es_mod());

-- ---------- Archivos: fotos y videos ----------
insert into storage.buckets (id, name, public, file_size_limit, allowed_mime_types)
values ('media', 'media', true, 52428800, array['image/jpeg', 'image/png', 'image/webp', 'image/gif', 'video/mp4', 'video/quicktime', 'video/webm'])
on conflict (id) do update set public = true, file_size_limit = excluded.file_size_limit, allowed_mime_types = excluded.allowed_mime_types;

drop policy if exists "media publica" on storage.objects;
create policy "media publica" on storage.objects for select using (bucket_id = 'media');
drop policy if exists "subir a mi carpeta" on storage.objects;
create policy "subir a mi carpeta" on storage.objects for insert to authenticated
  with check (bucket_id = 'media' and (storage.foldername(name))[1] = auth.uid()::text);
drop policy if exists "borrar mis archivos" on storage.objects;
create policy "borrar mis archivos" on storage.objects for delete
  using (bucket_id = 'media' and ((storage.foldername(name))[1] = auth.uid()::text or public.es_mod()));
