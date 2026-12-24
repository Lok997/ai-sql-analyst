
import os
from dotenv import load_dotenv
from google import genai
from google.genai import types

from schema import get_schema, format_schema

load_dotenv()


# -----------------------------
# Gemini Client Configuration
# -----------------------------

client = genai.Client(
    api_key=os.getenv("GEMINI_API_KEY"),
    http_options=types.HttpOptions(
        timeout=15000
    )
)


# -----------------------------
# Demo SQL Fallback
# -----------------------------

def demo_sql(question):
    """
    Temporary fallback SQL queries.
    Used when Gemini API is unavailable.
    """

    q = question.lower().strip()

    if "top 5" in q and "expensive" in q:
        return """
SELECT product_id, product_name, category, price, stock_quantity
FROM products
ORDER BY price DESC
LIMIT 5;
"""

    if "price greater than 3000" in q or "price above 3000" in q:
        return """
SELECT product_id, product_name, category, price, stock_quantity
FROM products
WHERE price > 3000
ORDER BY price DESC;
"""

    if "all products" in q:
        return """
SELECT product_id, product_name, category, price, stock_quantity
FROM products;
"""

    if "all customers" in q:
        return """
SELECT * FROM customers;
"""

    if "electronics" in q:
        return """
SELECT product_id, product_name, category, price, stock_quantity
FROM products
WHERE category = 'Electronics';
"""

    if "furniture" in q:
        return """
SELECT product_id, product_name, category, price, stock_quantity
FROM products
WHERE category = 'Furniture';
"""

    return """
SELECT product_id, product_name, category, price, stock_quantity
FROM products
ORDER BY price DESC
LIMIT 5;
"""


# -----------------------------
# Generate SQL using Gemini
# -----------------------------

def generate_sql(question):

    try:

        print("[Gemini] Getting database schema...")

        schema = get_schema()

        formatted_schema = format_schema(schema)

        prompt = f"""
You are an expert MySQL SQL generator.

Database schema:

{formatted_schema}

User question:

{question}

Generate ONLY one valid MySQL SELECT query.

Rules:
- Only SELECT queries are allowed.
- Do not use INSERT, UPDATE, DELETE, DROP, ALTER or CREATE.
- Use only tables and columns that exist in the schema.
- Return only SQL.
- Do not include markdown code fences.
"""

        print("[Gemini] Sending request...")

        response = client.models.generate_content(
            model="gemini-3.8-flash",
            contents=prompt
        )

        if not response.text:
            raise ValueError("Gemini returned an empty response.")

        sql = response.text.strip()

        sql = sql.replace("```sql", "")
        sql = sql.replace("```mysql", "")
        sql = sql.replace("```", "")

        sql = sql.strip()

        print("[Gemini] SQL generated successfully.")

        return sql

    except Exception as e:

        print("[Gemini] API or schema error.")
        print("[Gemini] Switching to Demo Mode.")
        print("[Gemini] Reason:", str(e))

        return demo_sql(question)


# -----------------------------
# Run from Terminal
# -----------------------------

if __name__ == "__main__":

    question = input(
        "Ask a question about your database: "
    )

    sql = generate_sql(question)

    print("\nGenerated SQL:")
    print(sql)
