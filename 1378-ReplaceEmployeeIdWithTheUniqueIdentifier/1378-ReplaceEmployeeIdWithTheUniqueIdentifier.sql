-- Last updated: 12/25/2026, 4:07:41 PM
# Write your MySQL query statement below
select eu.unique_id,e.name from Employees e left join EmployeeUNI eu on eu.id=e.id;