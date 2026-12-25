-- Last updated: 12/25/2026, 4:07:02 PM
select r.contest_id, round(100.0*count(r.user_id)/(select count(*) from users),2) as percentage
from register r left join users u 
on u.user_id=r.user_id
group by r.contest_id
order by percentage desc, r.contest_id;