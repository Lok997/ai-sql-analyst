def format_results(results):
    if not results:
        return "No results found."

    lines = []

    for row in results:
        lines.append(" | ".join(
            f"{key}: {value}"
            for key, value in row.items()
        ))

    return "\n".join(lines)


if __name__ == "__main__":
    test_results = [
        {
            "product_id": 1,
            "product_name": "Laptop",
            "category": "Electronics",
            "price": 65000
        },
        {
            "product_id": 4,
            "product_name": "Office Chair",
            "category": "Furniture",
            "price": 8500
        }
    ]

    print(format_results(test_results))