alter table public.quote_requests add column customer_email_status text not null default 'disabled'
 check (customer_email_status in ('disabled','pending','accepted','failed','unconfirmed')),
 add column customer_email_accepted_at timestamptz;
