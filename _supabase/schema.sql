-- Find help (nannies, babysitters, house cleaners) on nurturedbyaanchal.com
-- Supabase database: tables, privacy rules (row level security), search and messaging.
-- Written by Claude for Anuj, Dec 22, 2026. Run once in a NEW Supabase project (SQL editor, or the Supabase connector).
-- Safe to run again: it drops and recreates functions and policies, and only creates tables that don't exist.
--
-- What is public:   approved caregiver cards (first name, last initial, area, rate, kinds, about, ages, languages,
--                   availability, badges with month, photo, how recently active). Never: email, phone, address,
--                   exact location, ID or police check files.
-- Who sees what:    a caregiver sees and edits their own profile; a parent and a caregiver see only their own
--                   conversations; admins (people.is_admin) see everything and approve profiles.

create extension if not exists postgis with schema extensions;

-- ---------- people: everyone who signs in (parents, caregivers, admins) ----------
create table if not exists public.people (
  id uuid primary key references auth.users on delete cascade,
  display_name text not null default '' check (char_length(display_name) <= 40),
  is_admin boolean not null default false,
  blocked boolean not null default false,       -- set by an admin; a blocked account can't message
  created_at timestamptz not null default now()
);

-- ---------- caregivers: one public profile per caregiver account ----------
create table if not exists public.caregivers (
  id uuid primary key references public.people on delete cascade,
  first_name text not null check (char_length(first_name) between 1 and 30),
  last_initial text not null default '' check (char_length(last_initial) <= 1),
  kinds text[] not null check (cardinality(kinds) between 1 and 3 and kinds <@ array['babysitter','nanny','cleaner']),
  area text not null check (char_length(area) between 2 and 60),          -- neighbourhood and city, shown publicly
  loc extensions.geography(point) not null,                               -- rounded to about 1 km before saving
  rate int not null check (rate between 15 and 150),                      -- dollars an hour
  about text not null default '' check (char_length(about) <= 1200),
  ages text[] not null default '{}' check (ages <@ array['infant','toddler','preschool','school']),
  languages text[] not null default '{}' check (cardinality(languages) <= 8),
  years int not null default 0 check (years between 0 and 60),
  extras text[] not null default '{}' check (extras <@ array['drives','pickup','cooking','pets','special_needs','overnight','tutoring','deep_clean','laundry','eco_products']),
  availability jsonb not null default '{}'::jsonb,                        -- {"mon":["am","pm","eve"], ...}
  photo_path text,                                                        -- path in the "photos" bucket
  status text not null default 'pending' check (status in ('pending','approved','paused','removed')),
  police_seen date,                                                       -- set by an admin after seeing the check
  first_aid_seen date,                                                    -- set by an admin after seeing the certificate
  approved_at timestamptz,
  note_to_admin text not null default '' check (char_length(note_to_admin) <= 500),
  last_active timestamptz not null default now(),
  created_at timestamptz not null default now(),
  updated_at timestamptz not null default now()
);
create index if not exists caregivers_loc_idx on public.caregivers using gist (loc);
create index if not exists caregivers_status_idx on public.caregivers (status, last_active);

-- ---------- uploaded police checks and first aid certificates, waiting for a person to look ----------
create table if not exists public.check_uploads (
  id bigint generated always as identity primary key,
  caregiver_id uuid not null references public.caregivers on delete cascade,
  kind text not null check (kind in ('police','first_aid')),
  file_path text not null,                                                -- in the private "checks" bucket; deleted after review
  status text not null default 'waiting' check (status in ('waiting','accepted','rejected')),
  created_at timestamptz not null default now()
);

-- ---------- conversations and messages ----------
create table if not exists public.conversations (
  id bigint generated always as identity primary key,
  parent_id uuid not null references public.people on delete cascade,
  caregiver_id uuid not null references public.caregivers on delete cascade,
  created_at timestamptz not null default now(),
  last_message_at timestamptz not null default now(),
  unique (parent_id, caregiver_id),
  check (parent_id <> caregiver_id)
);
create table if not exists public.messages (
  id bigint generated always as identity primary key,
  conversation_id bigint not null references public.conversations on delete cascade,
  sender_id uuid not null references public.people on delete cascade,
  body text not null check (char_length(body) between 1 and 2000),
  created_at timestamptz not null default now(),
  read_at timestamptz
);
create index if not exists messages_conv_idx on public.messages (conversation_id, created_at);

create table if not exists public.blocks (
  blocker uuid not null references public.people on delete cascade,
  blocked uuid not null references public.people on delete cascade,
  created_at timestamptz not null default now(),
  primary key (blocker, blocked)
);

create table if not exists public.reports (
  id bigint generated always as identity primary key,
  reporter uuid references public.people on delete set null,
  caregiver_id uuid references public.caregivers on delete cascade,
  message_id bigint references public.messages on delete cascade,
  reason text not null check (reason in ('fake','unsafe','rude','spam','scam','other')),
  details text not null default '' check (char_length(details) <= 1000),
  status text not null default 'open' check (status in ('open','closed')),
  created_at timestamptz not null default now()
);

-- the "new message" email goes at most once an hour per person (see functions/notify)
create table if not exists public.notices (
  person_id uuid primary key references public.people on delete cascade,
  last_sent timestamptz not null
);

-- ---------- helpers ----------
create or replace function public.is_admin() returns boolean
language sql stable security definer set search_path = public as $$
  select coalesce((select is_admin from public.people where id = auth.uid()), false)
$$;

create or replace function public.is_blocked_pair(a uuid, b uuid) returns boolean
language sql stable security definer set search_path = public as $$
  select exists (select 1 from public.blocks where (blocker = a and blocked = b) or (blocker = b and blocked = a))
$$;

-- every new sign-in gets a people row
create or replace function public.on_new_user() returns trigger
language plpgsql security definer set search_path = public as $$
begin
  insert into public.people (id) values (new.id) on conflict do nothing;
  return new;
end $$;
drop trigger if exists on_auth_user_created on auth.users;
create trigger on_auth_user_created after insert on auth.users for each row execute function public.on_new_user();

-- people can't make themselves admins or unblock themselves
-- (trigger functions run as the signed-in person, so the setup SQL, run as the database owner, may still make admins)
create or replace function public.signed_in_non_admin() returns boolean
language sql stable as $$ select current_user in ('anon', 'authenticated') and not public.is_admin() $$;

create or replace function public.protect_people() returns trigger
language plpgsql set search_path = public as $$
begin
  if public.signed_in_non_admin() then
    new.is_admin := old.is_admin;
    new.blocked := old.blocked;
  end if;
  return new;
end $$;
drop trigger if exists protect_people on public.people;
create trigger protect_people before update on public.people for each row execute function public.protect_people();

-- caregivers can't approve themselves or give themselves badges; a changed photo or "about" goes back for review
create or replace function public.protect_caregiver() returns trigger
language plpgsql set search_path = public as $$
begin
  new.updated_at := now();
  if tg_op = 'INSERT' then
    if public.signed_in_non_admin() then
      new.status := 'pending'; new.police_seen := null; new.first_aid_seen := null; new.approved_at := null;
    end if;
    new.loc := extensions.st_setsrid(extensions.st_makepoint(
      round(extensions.st_x(new.loc::extensions.geometry)::numeric, 2), round(extensions.st_y(new.loc::extensions.geometry)::numeric, 2)), 4326)::extensions.geography;
    return new;
  end if;
  if public.signed_in_non_admin() then
    new.police_seen := old.police_seen; new.first_aid_seen := old.first_aid_seen; new.approved_at := old.approved_at;
    -- owners may pause, or send back for review; a paused profile that was approved before may come straight back
    if new.status <> old.status and not (new.status in ('paused','pending')
       or (new.status = 'approved' and old.status = 'paused' and old.approved_at is not null)) then
      new.status := old.status;
    end if;
    if old.status = 'removed' then new.status := 'removed'; end if;
    if old.status = 'approved' and new.status = 'approved'
       and (new.photo_path is distinct from old.photo_path or new.about <> old.about or new.first_name <> old.first_name) then
      new.status := 'pending';
    end if;
  elsif new.status = 'approved' and old.status <> 'approved' then
    new.approved_at := now();
  end if;
  if new.loc is distinct from old.loc then
    new.loc := extensions.st_setsrid(extensions.st_makepoint(
      round(extensions.st_x(new.loc::extensions.geometry)::numeric, 2), round(extensions.st_y(new.loc::extensions.geometry)::numeric, 2)), 4326)::extensions.geography;
  end if;
  return new;
end $$;
drop trigger if exists protect_caregiver on public.caregivers;
create trigger protect_caregiver before insert or update on public.caregivers for each row execute function public.protect_caregiver();

-- ---------- row level security ----------
alter table public.people enable row level security;
alter table public.caregivers enable row level security;
alter table public.check_uploads enable row level security;
alter table public.conversations enable row level security;
alter table public.messages enable row level security;
alter table public.blocks enable row level security;
alter table public.reports enable row level security;
alter table public.notices enable row level security;   -- no policies: only the server function reads it

drop policy if exists people_self on public.people;
create policy people_self on public.people for select using (id = auth.uid() or public.is_admin());
drop policy if exists people_update on public.people;
create policy people_update on public.people for update using (id = auth.uid() or public.is_admin());

-- public sees approved profiles that were active in the last 30 days; owners see their own; admins see all
drop policy if exists caregivers_read on public.caregivers;
create policy caregivers_read on public.caregivers for select using (
  (status = 'approved' and last_active > now() - interval '30 days') or id = auth.uid() or public.is_admin());
drop policy if exists caregivers_insert on public.caregivers;
create policy caregivers_insert on public.caregivers for insert with check (id = auth.uid());
drop policy if exists caregivers_update on public.caregivers;
create policy caregivers_update on public.caregivers for update using (id = auth.uid() or public.is_admin());
drop policy if exists caregivers_delete on public.caregivers;
create policy caregivers_delete on public.caregivers for delete using (id = auth.uid() or public.is_admin());
-- the exact (rounded) location and the admin note are never sent to the browser by a plain read
revoke select on public.caregivers from anon, authenticated;
grant select (id, first_name, last_initial, kinds, area, rate, about, ages, languages, years, extras, availability,
  photo_path, status, police_seen, first_aid_seen, approved_at, last_active, created_at) on public.caregivers to anon, authenticated;
grant insert, update, delete on public.caregivers to authenticated;

drop policy if exists checks_rw on public.check_uploads;
create policy checks_rw on public.check_uploads for select using (caregiver_id = auth.uid() or public.is_admin());
drop policy if exists checks_insert on public.check_uploads;
create policy checks_insert on public.check_uploads for insert with check (caregiver_id = auth.uid() and status = 'waiting');
drop policy if exists checks_admin on public.check_uploads;
create policy checks_admin on public.check_uploads for update using (public.is_admin());

drop policy if exists conv_read on public.conversations;
create policy conv_read on public.conversations for select using (auth.uid() in (parent_id, caregiver_id) or public.is_admin());
-- conversations are only started through start_conversation()

drop policy if exists msg_read on public.messages;
create policy msg_read on public.messages for select using (
  exists (select 1 from public.conversations c where c.id = conversation_id and (auth.uid() in (c.parent_id, c.caregiver_id) or public.is_admin())));
drop policy if exists msg_insert on public.messages;
create policy msg_insert on public.messages for insert with check (
  sender_id = auth.uid()
  and not coalesce((select blocked from public.people where id = auth.uid()), true)
  and exists (select 1 from public.conversations c where c.id = conversation_id and auth.uid() in (c.parent_id, c.caregiver_id)
              and not public.is_blocked_pair(c.parent_id, c.caregiver_id)));
drop policy if exists msg_mark_read on public.messages;
create policy msg_mark_read on public.messages for update using (
  sender_id <> auth.uid() and exists (select 1 from public.conversations c where c.id = conversation_id and auth.uid() in (c.parent_id, c.caregiver_id)));

drop policy if exists blocks_own on public.blocks;
create policy blocks_own on public.blocks for all using (blocker = auth.uid()) with check (blocker = auth.uid());

drop policy if exists reports_insert on public.reports;
create policy reports_insert on public.reports for insert with check (reporter = auth.uid());
drop policy if exists reports_admin on public.reports;
create policy reports_admin on public.reports for select using (public.is_admin());
drop policy if exists reports_admin_upd on public.reports;
create policy reports_admin_upd on public.reports for update using (public.is_admin());

-- messages: no more than 60 an hour from one person; keeps the conversation's "last message" time
create or replace function public.message_guard() returns trigger
language plpgsql security definer set search_path = public as $$
begin
  if (select count(*) from public.messages where sender_id = new.sender_id and created_at > now() - interval '1 hour') >= 60 then
    raise exception 'Too many messages in an hour. Please try again later.';
  end if;
  update public.conversations set last_message_at = now() where id = new.conversation_id;
  update public.caregivers set last_active = now() where id = new.sender_id;
  return new;
end $$;
drop trigger if exists message_guard on public.messages;
create trigger message_guard before insert on public.messages for each row execute function public.message_guard();

-- only read_at may change on a message
create or replace function public.message_lock() returns trigger
language plpgsql as $$
begin
  new.body := old.body; new.sender_id := old.sender_id; new.conversation_id := old.conversation_id; new.created_at := old.created_at;
  return new;
end $$;
drop trigger if exists message_lock on public.messages;
create trigger message_lock before update on public.messages for each row execute function public.message_lock();

-- ---------- functions the site calls ----------

-- search: nearest active approved caregivers of one kind, within max_km. Returns distance, never coordinates.
drop function if exists public.search_caregivers(float8, float8, text, int, int, int, int, boolean, boolean, text[], text[]);
create or replace function public.search_caregivers(
  lat float8, lng float8, kind text, max_km int default 15, lim int default 10, off int default 0,
  max_rate int default null, need_police boolean default false, need_first_aid boolean default false,
  need_ages text[] default null, need_extras text[] default null)
returns table (id uuid, first_name text, last_initial text, kinds text[], area text, rate int, about text, ages text[],
  languages text[], years int, extras text[], availability jsonb, photo_path text, police_seen date, first_aid_seen date,
  last_active timestamptz, km numeric, total bigint)
language sql stable security definer set search_path = public, extensions as $$
  with here as (select st_setsrid(st_makepoint(lng, lat), 4326)::geography as g),
  hits as (
    select c.*, st_distance(c.loc, here.g) / 1000.0 as d
    from public.caregivers c, here
    where c.status = 'approved' and c.last_active > now() - interval '30 days'
      and kind = any(c.kinds)
      and st_dwithin(c.loc, here.g, least(greatest(max_km, 1), 60) * 1000)
      and (max_rate is null or c.rate <= max_rate)
      and (not need_police or c.police_seen is not null)
      and (not need_first_aid or c.first_aid_seen is not null)
      and (need_ages is null or c.ages && need_ages)
      and (need_extras is null or c.extras @> need_extras)
  )
  select h.id, h.first_name, h.last_initial, h.kinds, h.area, h.rate, h.about, h.ages, h.languages, h.years, h.extras,
    h.availability, h.photo_path, h.police_seen, h.first_aid_seen, h.last_active,
    round(greatest(h.d, 0.5)::numeric, 1) as km, count(*) over () as total
  from hits h
  -- nearest first, but someone active this week ranks ahead of someone a little closer who has been away
  order by (h.d + case when h.last_active > now() - interval '7 days' then 0 else 3 end), h.last_active desc
  limit least(greatest(lim, 1), 30) offset greatest(off, 0)
$$;
grant execute on function public.search_caregivers to anon, authenticated;

-- start a conversation with a caregiver (or reuse the one you have) and send the first message
create or replace function public.start_conversation(caregiver uuid, body text) returns bigint
language plpgsql security definer set search_path = public as $$
declare me uuid := auth.uid(); cid bigint;
begin
  if me is null then raise exception 'Please sign in first.'; end if;
  if coalesce((select blocked from public.people where id = me), true) then raise exception 'This account can''t send messages.'; end if;
  if me = caregiver then raise exception 'That''s your own profile.'; end if;
  if not exists (select 1 from public.caregivers where id = caregiver and status = 'approved') then raise exception 'This profile isn''t available.'; end if;
  if public.is_blocked_pair(me, caregiver) then raise exception 'You can''t message this person.'; end if;
  select id into cid from public.conversations where parent_id = me and caregiver_id = caregiver;
  if cid is null then
    -- new accounts can start at most 10 new conversations a day
    if (select count(*) from public.conversations where parent_id = me and created_at > now() - interval '1 day') >= 10 then
      raise exception 'You''ve started 10 new conversations today. Please try again tomorrow.';
    end if;
    insert into public.conversations (parent_id, caregiver_id) values (me, caregiver) returning id into cid;
  end if;
  insert into public.messages (conversation_id, sender_id, body) values (cid, me, body);
  return cid;
end $$;
grant execute on function public.start_conversation to authenticated;

-- inbox: my conversations with the other person's name, photo and unread count
create or replace function public.my_inbox() returns table (id bigint, other_id uuid, other_name text, other_photo text,
  i_am_caregiver boolean, last_message_at timestamptz, last_body text, unread bigint)
language sql stable security definer set search_path = public as $$
  select c.id,
    case when c.parent_id = auth.uid() then c.caregiver_id else c.parent_id end,
    case when c.parent_id = auth.uid() then cg.first_name || coalesce(' ' || nullif(cg.last_initial,'') || '.', '')
         else coalesce(nullif(p.display_name, ''), 'A parent') end,
    case when c.parent_id = auth.uid() then cg.photo_path else null end,
    c.caregiver_id = auth.uid(),
    c.last_message_at,
    (select left(m.body, 120) from public.messages m where m.conversation_id = c.id order by m.created_at desc limit 1),
    (select count(*) from public.messages m where m.conversation_id = c.id and m.sender_id <> auth.uid() and m.read_at is null)
  from public.conversations c
  join public.caregivers cg on cg.id = c.caregiver_id
  join public.people p on p.id = c.parent_id
  where auth.uid() in (c.parent_id, c.caregiver_id)
  order by c.last_message_at desc
$$;
grant execute on function public.my_inbox to authenticated;

-- caregivers call this when they open the site, so their card shows "Active today"
create or replace function public.touch() returns void
language sql security definer set search_path = public as $$
  update public.caregivers set last_active = now() where id = auth.uid() and last_active < now() - interval '1 hour'
$$;
grant execute on function public.touch to authenticated;

-- admin: approve, pause or remove a profile, and record checks seen (the file is deleted by the admin page afterwards)
create or replace function public.admin_set(caregiver uuid, new_status text default null, police date default null,
  first_aid date default null) returns void
language plpgsql security definer set search_path = public as $$
begin
  if not public.is_admin() then raise exception 'Admins only.'; end if;
  update public.caregivers set
    status = coalesce(new_status, status),
    police_seen = coalesce(police, police_seen),
    first_aid_seen = coalesce(first_aid, first_aid_seen)
  where id = caregiver;
end $$;
grant execute on function public.admin_set to authenticated;

-- admin: profiles waiting for review, with the private note the caregiver left for us
create or replace function public.admin_pending() returns table (id uuid, first_name text, last_initial text, kinds text[], area text,
  rate int, about text, languages text[], years int, photo_path text, note_to_admin text, updated_at timestamptz)
language plpgsql stable security definer set search_path = public as $$
begin
  if not public.is_admin() then raise exception 'Admins only.'; end if;
  return query select c.id, c.first_name, c.last_initial, c.kinds, c.area, c.rate, c.about, c.languages, c.years, c.photo_path,
    c.note_to_admin, c.updated_at from public.caregivers c where c.status = 'pending' order by c.updated_at;
end $$;
grant execute on function public.admin_pending to authenticated;

-- anyone can delete their own account; profile, messages and conversations go with it (cascade)
create or replace function public.delete_me() returns void
language sql security definer set search_path = public as $$
  delete from auth.users where id = auth.uid()
$$;
grant execute on function public.delete_me to authenticated;

-- ---------- live updates for the inbox ----------
do $$ begin
  begin alter publication supabase_realtime add table public.messages; exception when duplicate_object then null; end;
end $$;

-- ---------- file storage ----------
-- photos: public to view, 1 MB, images only; each person writes only in their own folder (<user id>/...)
insert into storage.buckets (id, name, public, file_size_limit, allowed_mime_types)
values ('photos', 'photos', true, 1048576, array['image/webp','image/jpeg','image/png'])
on conflict (id) do update set public = true, file_size_limit = 1048576, allowed_mime_types = array['image/webp','image/jpeg','image/png'];
-- checks: private, 5 MB; the caregiver uploads, only admins can open; deleted after review
insert into storage.buckets (id, name, public, file_size_limit, allowed_mime_types)
values ('checks', 'checks', false, 5242880, array['image/webp','image/jpeg','image/png','application/pdf'])
on conflict (id) do update set public = false, file_size_limit = 5242880, allowed_mime_types = array['image/webp','image/jpeg','image/png','application/pdf'];

drop policy if exists photos_write on storage.objects;
create policy photos_write on storage.objects for insert to authenticated
  with check (bucket_id = 'photos' and (storage.foldername(name))[1] = auth.uid()::text);
drop policy if exists photos_update on storage.objects;
create policy photos_update on storage.objects for update to authenticated
  using (bucket_id = 'photos' and (storage.foldername(name))[1] = auth.uid()::text);
drop policy if exists photos_delete on storage.objects;
create policy photos_delete on storage.objects for delete to authenticated
  using (bucket_id = 'photos' and ((storage.foldername(name))[1] = auth.uid()::text or public.is_admin()));
drop policy if exists checks_write on storage.objects;
create policy checks_write on storage.objects for insert to authenticated
  with check (bucket_id = 'checks' and (storage.foldername(name))[1] = auth.uid()::text);
drop policy if exists checks_admin_read on storage.objects;
create policy checks_admin_read on storage.objects for select to authenticated
  using (bucket_id = 'checks' and public.is_admin());
drop policy if exists checks_admin_delete on storage.objects;
create policy checks_admin_delete on storage.objects for delete to authenticated
  using (bucket_id = 'checks' and public.is_admin());

-- ---------- make the first admin (run once, after Anuj or Aanchal has signed in on the site once) ----------
-- update public.people set is_admin = true where id = (select id from auth.users where email = 'THEIR EMAIL');
