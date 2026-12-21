-- Read only. Replace the two local dates for a new review.
-- Only signups with a full 168 hours before the cutoff enter the funnel.
-- Repeat actions use their own mature subset, 24 to <336 hours from first save.
-- Current owner records are a proxy. Transfers/deletions can change prior counts.
with bounds as (
  select date '2026-09-21'::timestamp at time zone 'America/Denver' as start_at,
         date '2026-12-20'::timestamp at time zone 'America/Denver' as end_at
), members as (
  select p.id, lower(p.email) as address, p.onboarding_role, p.created_date as signup,
         p.created_date + interval '168 hours' as deadline, b.end_at
  from public.profiles p cross join bounds b
  where p.role = 'user' and coalesce(p.email, '') <> ''
    and lower(p.email) !~ '(example[.]com|example[.]org|[+]test|@test[.]|[+]qa|^demo@)'
    and p.created_date >= b.start_at and p.created_date + interval '168 hours' < b.end_at
), owned as (
  select m.id as member, g.id as gecko, g.created_date as created
  from members m join public.geckos g
    on g.owner_profile_id = m.id or (g.owner_profile_id is null and lower(g.created_by) = m.address)
), first_save as (
  select m.*, (select min(created) from owned o where o.member = m.id) as saved
  from members m
), events as (
  select f.id as member, lower(e.event_name) as evt, e.created_date as ts,
         e.properties->>'action' as action, e.properties->>'outcome' as outcome,
         e.properties->>'placement' as placement
  from first_save f join public.user_events e on lower(e.user_email) = f.address
  where e.created_date >= f.signup and e.created_date < f.end_at
    and coalesce(e.properties->>'is_admin','false') <> 'true'
), before_save as (
  select e.* from events e join first_save f on e.member = f.id
  where e.ts < f.deadline and (f.saved is null or e.ts < f.saved)
), choice as (
  select f.*, (select min(ts) from before_save e where e.member = f.id
    and evt = 'first_gecko_flow' and action = 'choose_photo') as photo
  from first_save f
), result as (
  select c.*, (select min(ts) from before_save e where e.member = c.id
    and ts >= photo and evt = 'morph_id_result' and outcome = 'success') as success
  from choice c
), clicks as (
  select r.*, (select min(ts) from before_save e where e.member = r.id
    and ts >= success and evt = 'morph_id_add_to_collection_clicked') as clicked,
    (select min(ts) from before_save e where e.member = r.id
    and ts >= success and evt = 'morph_id_add_visible' and placement = 'first_record') as guided_view
  from result r
), cohort as (
  select c.*, (saved >= signup and saved < deadline) as activated,
    (select min(ts) from before_save e where e.member = c.id
      and ts >= clicked and evt = 'morph_id_gecko_prefilled') as draft,
    saved + interval '24 hours' as follow_from, saved + interval '336 hours' as follow_until
  from clicks c
), mature as (
  select c.id,
    exists(select from events e where e.member = c.id and evt = 'page_view'
           and ts >= follow_from and ts < follow_until) as viewed,
    exists(select from owned o where o.member = c.id
           and created >= follow_from and created < follow_until) as added,
    exists(select from owned o join public.weight_records w on o.gecko = w.gecko_id
           where o.member = c.id and w.weight_grams > 0
           and w.created_date >= follow_from and w.created_date < follow_until) as weighed,
    exists(select from owned o join public.feeding_records f on o.gecko = f.animal_id
           where o.member = c.id and f.created_date >= follow_from and f.created_date < follow_until) as fed
  from cohort c where activated and follow_until <= end_at
)
select case when grouping(c.onboarding_role) = 1 then 'all' else c.onboarding_role end as segment,
  count(*) as signups, count(*) filter (where activated) as saved_week_one,
  count(photo) as chose_photo, count(success) as successful_result,
  count(guided_view) as guided_button_visible, count(clicked) as clicked_after_result,
  count(*) filter (where guided_view <= clicked) as clicked_after_guided_view,
  count(draft) as prefilled, count(*) filter (where activated and draft is not null) as saved_after_draft,
  count(*) filter (where activated and success is not null) as saved_any_route_after_result,
  count(m.id) as mature_savers, count(*) filter (where viewed) as later_page,
  count(*) filter (where added) as later_gecko, count(*) filter (where weighed) as later_weight,
  count(*) filter (where fed) as later_feed, count(*) filter (where added or weighed or fed) as later_action
from cohort c left join mature m on c.id = m.id
group by grouping sets ((c.onboarding_role), ())
having grouping(c.onboarding_role) = 1 or c.onboarding_role = 'breeder';
