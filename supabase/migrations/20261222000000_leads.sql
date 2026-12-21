-- Pilot sign-ups and contact messages from the website.
create table public.leads (
  id bigint generated always as identity primary key,
  created_at timestamptz not null default now(),
  form text not null check (form in ('pilot', 'contact')),
  lang text not null check (lang in ('fi', 'en')),
  name text not null,
  email text not null,
  club text,
  team text,
  role text,
  phone text,
  players text,
  message text,
  consent boolean not null default false,
  page text
);

-- Only the website's server key can add rows. Browsers have no access at all.
alter table public.leads enable row level security;
revoke all on public.leads from anon, authenticated, service_role;
grant insert on public.leads to service_role;
