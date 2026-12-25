-- Last updated: 12/25/2026, 4:05:55 PM
select teacher_id, count(distinct subject_id) as cnt
from teacher
group by teacher_id
order by teacher_id;