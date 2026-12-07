SELECT
    COUNT(*) AS total_shipment_records,
    COUNT(DISTINCT order_id) AS total_orders
FROM shipments;


SELECT
    delivery_status,
    COUNT(*) AS total_records
FROM shipments
GROUP BY delivery_status
ORDER BY total_records DESC;


SELECT
    COUNT(*) AS delayed_records
FROM shipments
WHERE is_delayed = 1;


SELECT
    ROUND(AVG(delivery_delay_days), 2)
        AS average_delay_all_days,
    ROUND(
        AVG(CASE
            WHEN delivery_delay_days > 0
            THEN delivery_delay_days
        END), 2
    ) AS average_delay_for_late_records
FROM shipments;


SELECT
    ROUND(
        SUM(CASE
            WHEN is_delayed = 0 THEN 1
            ELSE 0
        END) * 100.0 / COUNT(*), 2
    ) AS on_time_delivery_rate
FROM shipments;


SELECT
    order_region,
    COUNT(*) AS total_records,
    SUM(is_delayed) AS delayed_records,
    ROUND(AVG(delivery_delay_days), 2) AS average_delay
FROM shipments
GROUP BY order_region
ORDER BY delayed_records DESC;


SELECT
    shipping_mode,
    COUNT(*) AS total_records,
    SUM(is_delayed) AS delayed_records,
    ROUND(AVG(delivery_delay_days), 2) AS average_delay
FROM shipments
GROUP BY shipping_mode
ORDER BY average_delay DESC;


SELECT
    YEAR(order_date) AS order_year,
    MONTH(order_date) AS order_month,
    COUNT(*) AS total_records,
    SUM(is_delayed) AS delayed_records
FROM shipments
GROUP BY
    YEAR(order_date),
    MONTH(order_date)
ORDER BY order_year, order_month;