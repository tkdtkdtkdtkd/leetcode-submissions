-- Last updated: 12/25/2026, 4:08:24 PM
# Write your MySQL query statement below
select distinct author_id as id from Views where author_id=viewer_id order by id;