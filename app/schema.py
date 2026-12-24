from db import get_connection


def get_schema():
    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("SHOW TABLES")
    tables = cursor.fetchall()

    schema = {}

    for table in tables:
        table_name = table[0]

        cursor.execute(f"DESCRIBE {table_name}")
        columns = cursor.fetchall()

        schema[table_name] = [
            {
                "column": column[0],
                "type": column[1],
                "nullable": column[2],
                "key": column[3]
            }
            for column in columns
        ]

    cursor.close()
    connection.close()

    return schema


def format_schema(schema):
    formatted = []

    for table, columns in schema.items():
        formatted.append(f"Table: {table}")

        for column in columns:
            formatted.append(
                f"- {column['column']} "
                f"({column['type']}) "
                f"Key={column['key']}"
            )

        formatted.append("")

    return "\n".join(formatted)


if __name__ == "__main__":
    schema = get_schema()
    print(format_schema(schema))