-- D130 (phase 0): private bucket for the durable decision and ticket history.
-- No policy: only the secret key (the daily cycle) can read or write it.
insert into storage.buckets (id, name, public)
values ('fi-archive', 'fi-archive', false)
on conflict (id) do nothing;
