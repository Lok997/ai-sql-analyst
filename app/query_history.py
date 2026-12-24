
from app.db import get_connection


# -----------------------------
# Save Query History
# -----------------------------

def save_query(question, sql, status):

    connection = get_connection()
    cursor = connection.cursor()

    try:

        query = """
        INSERT INTO query_history
        (user_question, generated_sql, execution_status)
        VALUES (%s, %s, %s)
        """

        cursor.execute(
            query,
            (question, sql, status)
        )

        connection.commit()

    finally:

        cursor.close()
        connection.close()


# -----------------------------
# Get Query History
# -----------------------------

def get_query_history():

    connection = get_connection()
    cursor = connection.cursor(dictionary=True)

    try:

        query = """
        SELECT
            id,
            user_question,
            generated_sql,
            execution_status,
            created_at
        FROM query_history
        ORDER BY created_at DESC
        """

        cursor.execute(query)

        return cursor.fetchall()

    finally:

        cursor.close()
        connection.close()


# -----------------------------
# Clear Query History
# -----------------------------

def clear_query_history():

    connection = get_connection()
    cursor = connection.cursor()

    try:

        cursor.execute("DELETE FROM query_history")

        connection.commit()

    finally:

        cursor.close()
        connection.close()
