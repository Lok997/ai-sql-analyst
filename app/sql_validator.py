import re


FORBIDDEN_KEYWORDS = [
    "INSERT",
    "UPDATE",
    "DELETE",
    "DROP",
    "ALTER",
    "TRUNCATE",
    "CREATE",
    "RENAME",
    "GRANT",
    "REVOKE"
]


def validate_sql(sql):
    sql = sql.strip()

    if not sql:
        return False, "SQL query is empty."

    # Remove trailing semicolon for checking
    clean_sql = sql.rstrip(";").strip()

    # Only SELECT queries are allowed
    if not re.match(r"^SELECT\b", clean_sql, re.IGNORECASE):
        return False, "Only SELECT queries are allowed."

    # Block dangerous SQL keywords
    for keyword in FORBIDDEN_KEYWORDS:
        if re.search(rf"\b{keyword}\b", clean_sql, re.IGNORECASE):
            return False, f"Forbidden SQL keyword detected: {keyword}"

    return True, "SQL query is safe."


if __name__ == "__main__":
    test_queries = [
        "SELECT * FROM products;",
        "SELECT product_name FROM products WHERE price > 1000;",
        "DELETE FROM products;",
        "DROP TABLE products;",
        "UPDATE products SET price = 0;"
    ]

    for query in test_queries:
        valid, message = validate_sql(query)

        print("\nSQL:", query)
        print("Valid:", valid)
        print("Message:", message)