-- Run after the function is deployed. Replace PROJECT with the project's reference. No key is needed: /tick only reads the site's own
-- public list (nurturedbyaanchal.com/data/notify.json) and sends what is due, so an extra call from a stranger changes nothing.
create extension if not exists pg_cron;
create extension if not exists pg_net;
select cron.schedule('nba-alerts', '*/5 * * * *', $$ select net.http_post(url := 'https://PROJECT.supabase.co/functions/v1/push/tick', body := '{}'::jsonb) $$);
-- To pause all alerts:  select cron.unschedule('nba-alerts');
