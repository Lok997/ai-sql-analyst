from db import get_connection


def execute_sql(sql):
    connection = get_connection()
    cursor = connection.cursor(dictionary=True)

    try:
        cursor.execute(sql)

        results = cursor.fetchall()

        return results

    finally:
        cursor.close()
        connection.close()


if __name__ == "__main__":
    sql = """
    SELECT product_id, product_name, category, price, stock_quantity
    FROM products
    ORDER BY price DESC
    LIMIT 5;
    """

    results = execute_sql(sql)

    print("\nQuery Results:")

    for row in results:
        print(row)
        