-- Last updated: 12/25/2026, 4:08:11 PM
select query_name, round(avg(rating*1.0/position),2) as quality, 
round(100.0 * sum(case when rating<3 then 1 else 0 end)/count(*)*1.0,2) as poor_query_percentage
from Queries
group by query_name;