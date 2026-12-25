-- Last updated: 12/25/2026, 4:06:29 PM
select s.user_id, round(ifnull(sum(case when action='confirmed' then 1 else 0 end)/count(c.action),0),2) as confirmation_rate
from signups s left join confirmations c on c.user_id=s.user_id
group by s.user_id;