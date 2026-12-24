from app.query_history import save_query, get_query_history


# Test 1: Save a sample query

save_query(
    "Show me all products",
    "SELECT * FROM products;",
    "Success"
)

print("Query saved successfully!")


# Test 2: Fetch query history

history = get_query_history()

print("\nQuery History:")
print("----------------")

for item in history:
    print("ID:", item["id"])
    print("Question:", item["user_question"])
    print("SQL:", item["generated_sql"])
    print("Status:", item["execution_status"])
    print("Date:", item["created_at"])
    print("----------------")