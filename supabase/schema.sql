create table public.progress (
  user_id uuid not null default auth.uid() references auth.users(id) on delete cascade,
  page text not null check (char_length(page) <= 40),
  f jsonb not null check (pg_column_size(f) <= 262144),
  updated_at timestamptz not null default now(),
  primary key (user_id, page)
);
alter table public.progress enable row level security;
revoke all on public.progress from anon, authenticated;
grant select, insert, update on public.progress to authenticated;
create policy "own rows select" on public.progress for select to authenticated using ((select auth.uid()) = user_id);
create policy "own rows insert" on public.progress for insert to authenticated with check ((select auth.uid()) = user_id);
create policy "own rows update" on public.progress for update to authenticated using ((select auth.uid()) = user_id) with check ((select auth.uid()) = user_id);
