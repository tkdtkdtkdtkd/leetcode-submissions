-- Last updated: 12/25/2026, 4:10:36 PM
select e2.name as name 
from Employee e1 join Employee e2
on e1.managerId=e2.id
group by e2.name,e1.managerId
having count(e1.id)>=5;