-- D144: each account keeps its own choices (followed leagues and teams, market, theme).
-- One row per account. An active account reads and writes only its own row.
create table public.user_prefs (
  user_id    uuid primary key references auth.users (id) on delete cascade default auth.uid(),
  prefs      jsonb not null check (jsonb_typeof(prefs) = 'object' and length(prefs::text) <= 20000),
  updated_at timestamptz not null default now()
);

alter table public.user_prefs enable row level security;

create policy "an account reads its own choices" on public.user_prefs
  for select to authenticated using (user_id = (select auth.uid()) and (select private.is_active()));
create policy "an account saves its own choices" on public.user_prefs
  for insert to authenticated with check (user_id = (select auth.uid()) and (select private.is_active()));
create policy "an account changes its own choices" on public.user_prefs
  for update to authenticated using (user_id = (select auth.uid()) and (select private.is_active()))
  with check (user_id = (select auth.uid()));

revoke all on public.user_prefs from anon;
revoke delete, truncate on public.user_prefs from authenticated;
grant select, insert, update on public.user_prefs to authenticated;
