-- Alerts for the installable app (Claude, Dec 30, 2026). Run once in the Supabase project, then deploy index.ts as the function "push".
-- Everything sits in a private schema: the public data API can't see it, and only the function (as the database owner) uses it.
create schema if not exists push;
revoke all on schema push from public;

create table if not exists push.subscribers (
  id           bigint generated always as identity primary key,
  endpoint     text not null unique check (length(endpoint) between 20 and 1024),  -- the address the phone's browser gives us
  p256dh       text not null check (p256dh ~ '^[A-Za-z0-9_-]{86,88}$'),            -- the two halves of the lock: only that phone can read an alert
  auth         text not null check (auth ~ '^[A-Za-z0-9_-]{22,24}$'),
  topics       text[] not null check (cardinality(topics) between 1 and 5),
  created_at   date not null default current_date,
  last_seen    date not null default current_date,
  sent_days    date[] not null default '{}',     -- days it got an ordinary alert, last 7 only (for the limits)
  urgent_days  date[] not null default '{}'      -- same for urgent ones
);
create index if not exists subscribers_topics on push.subscribers using gin (topics);

create table if not exists push.messages (
  id          bigint generated always as identity primary key,
  slug        text not null unique,              -- one alert per story, ever
  topic       text not null,
  title       text not null,
  body        text not null,
  url         text not null,
  urgent      boolean not null default false,
  published   timestamptz not null,
  accepted_on date not null,                     -- Vancouver day
  state       text not null default 'sending' check (state in ('sending','done','late')),
  last_id     bigint not null default 0,         -- how far down the list this alert has got
  sent        int not null default 0,
  failed      int not null default 0,
  gone        int not null default 0
);

create table if not exists push.keys (           -- made by the function the first time it runs; nobody types or copies it
  one         boolean primary key default true check (one),
  public_key  text not null,
  private_jwk jsonb not null
);

alter table push.subscribers enable row level security;
alter table push.messages    enable row level security;
alter table push.keys        enable row level security;

-- The numbers worth looking at: how many phones, by topic, and how the last alerts went. Holds nothing about any one phone.
create or replace view push.summary as
  select 'phones'::text as what, count(*)::text as value from push.subscribers
  union all select 'phones: ' || t, count(*)::text from push.subscribers, unnest(topics) t group by t
  union all (select 'alert ' || accepted_on || ' ' || slug, state || ', sent ' || sent || ', failed ' || failed || ', phones gone ' || gone from push.messages order by id desc limit 10);
