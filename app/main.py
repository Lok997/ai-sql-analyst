from sql_generator import generate_sql
from sql_validator import validate_sql
from sql_executor import execute_sql
from result_formatter import format_results


def run_query(question):
    print("\nUser Question:")
    print(question)

    # Generate SQL using Gemini
    sql = generate_sql(question)

    print("\nGenerated SQL:")
    print(sql)

    # Validate SQL
    is_valid, message = validate_sql(sql)

    print("\nSQL Validation:")
    print(message)

    if not is_valid:
        print("Query execution stopped for safety.")
        return

    # Execute SQL
    results = execute_sql(sql)

    # Format results
    print("\nQuery Results:")
    print(format_results(results))


if __name__ == "__main__":
    question = input("\nAsk a question about your database: ")

    run_query(question)