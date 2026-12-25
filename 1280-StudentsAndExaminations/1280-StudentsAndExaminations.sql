-- Last updated: 12/25/2026, 4:07:54 PM
select st.student_id,st.student_name,su.subject_name,count(e.subject_name) as attended_exams 
from students st cross join subjects su left join examinations e 
on st.student_id=e.student_id and e.subject_name=su.subject_name
group by st.student_id,st.student_name,su.subject_name
order by st.student_id,su.subject_name;