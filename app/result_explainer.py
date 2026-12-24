from google import genai
import os
from dotenv import load_dotenv

load_dotenv()

client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))


def explain_results(question, sql, results):

    prompt = f"""
You are a data analyst.

User Question:
{question}

SQL Query:
{sql}

Query Results:
{results}

Explain the results in simple business language.

Give:
1. A short summary
2. Important observations
3. Useful business insight

Do not invent any information that is not present in the results.
Keep the explanation concise.
"""

    response = client.models.generate_content(
        model="gemini-3.8-flash",
        contents=prompt
    )

    return response.text


if __name__ == "__main__":

    question = "Show me the top 5 most expensive products"

    sql = """
    SELECT product_id, product_name, category, price, stock_quantity
    FROM products
    ORDER BY price DESC
    LIMIT 5;
    """

    results = [
        {
            "product_id": 1,
            "product_name": "Laptop",
            "category": "Electronics",
            "price": 65000,
            "stock_quantity": 25
        },
        {
            "product_id": 4,
            "product_name": "Office Chair",
            "category": "Furniture",
            "price": 8500,
            "stock_quantity": 30
        }
    ]

    explanation = explain_results(question, sql, results)

    print("\nAI Explanation:")
    print(explanation)