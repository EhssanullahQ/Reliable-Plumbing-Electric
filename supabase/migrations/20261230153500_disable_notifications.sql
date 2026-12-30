alter table public.quote_requests drop constraint quote_requests_notification_status_check,
 add constraint quote_requests_notification_status_check check (notification_status in ('pending','accepted','activation_required','failed','disabled')),
 alter column notification_status set default 'disabled';
