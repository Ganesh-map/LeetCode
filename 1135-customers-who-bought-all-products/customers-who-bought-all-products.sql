-- # Write your MySQL query statement below
-- select distinct(c.customer_id)
-- from customer as c
-- join product as p
-- on c.product_key = p.product_key


# Write your MySQL query statement below

SELECT  customer_id FROM Customer GROUP BY customer_id
HAVING COUNT(distinct product_key) = (SELECT COUNT(product_key) FROM Product)