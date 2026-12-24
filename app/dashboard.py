from app.db import get_connection


def get_dashboard_metrics():

    connection = get_connection()
    cursor = connection.cursor(dictionary=True)

    try:

        query = """
        SELECT
            (SELECT COUNT(*) FROM products) AS total_products,

            (SELECT COUNT(*) FROM customers) AS total_customers,

            (SELECT COUNT(*) FROM orders) AS total_orders,

            (
                SELECT COALESCE(SUM(oi.quantity * oi.unit_price), 0)
                FROM order_items oi
                JOIN orders o ON oi.order_id = o.order_id
                WHERE o.order_status <> 'Cancelled'
            ) AS total_revenue
        """

        cursor.execute(query)

        metrics = cursor.fetchone()

        return metrics

    finally:
        cursor.close()
        connection.close()
