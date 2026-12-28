-- 새 교육용 프로젝트에서만 실행. 기존 테이블에 덮어쓰지 않음.
create table public.training_diary (
 id bigint generated always as identity primary key,
 user_id uuid not null default auth.uid() references auth.users(id),
 content text not null check(length(content) between 1 and 500),
 created_at timestamptz not null default now()
);
alter table public.training_diary enable row level security;
grant select, insert, update on public.training_diary to authenticated;
create policy "read own" on public.training_diary for select to authenticated using ((select auth.uid()) = user_id);
create policy "insert own" on public.training_diary for insert to authenticated with check ((select auth.uid()) = user_id);
create policy "update own" on public.training_diary for update to authenticated using ((select auth.uid()) = user_id) with check ((select auth.uid()) = user_id);
-- 삭제 권한·정책은 제공하지 않는다.
