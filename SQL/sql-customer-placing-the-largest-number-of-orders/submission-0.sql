with orders_by_each as (
    select customer_number, count(customer_number) as no_of_orders from orders group by customer_number order by count(customer_number) desc
)

select customer_number from orders_by_each limit 1;