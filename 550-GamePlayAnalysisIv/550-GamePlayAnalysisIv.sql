-- Last updated: 12/25/2026, 4:08:28 PM
select round(
    count(distinct a.player_id)/count(distinct f.player_id),2
) as fraction
from 
(select player_id,min(event_date) as first_login
    from Activity 
    group by player_id
) f left join Activity a
on a.player_id=f.player_id
and a.event_date=date_add(f.first_login,interval 1 day);