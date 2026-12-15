select
    customer_id,
    count(*) as order_count,
    sum(amount) as total_amount
from {{ ref('example_orders') }}
group by customer_id
