-- D135: betPawa pages pasted by the owner on the site (page « Relevé betPawa »).
-- The owner copies the text of a betPawa page by hand and pastes it here; nothing reads betPawa
-- automatically (its terms forbid scripts, D64). The site reads the text in the browser, shows
-- the prices for checking, then saves the text and the rows it read. The daily cycle (secret key)
-- links each row to a match and marks the paste as imported.

create table public.betpawa_pastes (
  id          bigint generated always as identity primary key,
  created_at  timestamptz not null default now(),
  created_by  uuid not null default auth.uid(),
  market      text not null check (market in ('1X2', 'DC', '1UP', '2UP', 'BTTS', 'OU1.5', 'OU2.5', 'OU3.5', 'FG')),
  page_text   text not null check (length(page_text) <= 200000),
  rows        jsonb not null,
  n_rows      int not null,
  imported_at timestamptz,
  import_note jsonb
);

alter table public.betpawa_pastes enable row level security;

create policy "super admin reads the pastes" on public.betpawa_pastes
  for select to authenticated using ((select private.is_superadmin()));
create policy "super admin deletes a paste" on public.betpawa_pastes
  for delete to authenticated using ((select private.is_superadmin()));

revoke all on public.betpawa_pastes from anon;
revoke insert, update, truncate on public.betpawa_pastes from authenticated;

-- The only way to write: checked for the super admin, sizes bounded.
create function public.save_betpawa_paste(p_market text, p_text text, p_rows jsonb) returns bigint
  language plpgsql security definer set search_path = '' as $$
declare
  new_id bigint;
begin
  if not (select private.is_superadmin()) then
    raise exception 'réservé au super admin';
  end if;
  if jsonb_typeof(p_rows) <> 'array' or jsonb_array_length(p_rows) = 0 or jsonb_array_length(p_rows) > 2000 then
    raise exception 'aucune cote lue, ou trop de lignes';
  end if;
  insert into public.betpawa_pastes (market, page_text, rows, n_rows, created_by)
  values (p_market, p_text, p_rows, jsonb_array_length(p_rows), (select auth.uid()))
  returning id into new_id;
  return new_id;
end $$;

revoke execute on function public.save_betpawa_paste(text, text, jsonb) from public, anon;
grant execute on function public.save_betpawa_paste(text, text, jsonb) to authenticated;
