create table public.quote_requests (
 id uuid primary key,
 created_at timestamptz not null default now(),
 name text not null check(length(name) between 1 and 60),
 email text not null check(length(email) between 5 and 254),
 phone text not null check(length(phone) between 7 and 22),
 postcode text not null,
 service text not null,
 request text not null check(length(request) between 1 and 430),
 source_hash text not null,
 notification_status text not null default 'pending' check(notification_status in ('pending','accepted','activation_required','failed')),
 notified_at timestamptz
);
alter table public.quote_requests enable row level security;
revoke all on public.quote_requests from public,anon,authenticated;
grant select,insert,update on public.quote_requests to service_role;
create index quote_created on public.quote_requests(created_at desc);
create function public.limit_quote_rate() returns trigger language plpgsql set search_path='' as $$
begin
 perform pg_advisory_xact_lock(4839143);
 if (select count(*) from public.quote_requests where created_at>now()-interval '10 minutes' and (source_hash=new.source_hash or lower(email)=lower(new.email)))>=5
 or (select count(*) from public.quote_requests where created_at>now()-interval '1 hour')>=100 then
 raise sqlstate 'PT429' using message='Too many requests';
 end if;
 return new;
end $$;
revoke all on function public.limit_quote_rate() from public,anon,authenticated;
create trigger limit_quotes before insert on public.quote_requests for each row execute function public.limit_quote_rate();
alter table public.quote_requests add column if not exists notification_error text;
