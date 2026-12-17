from db_connection import get_connection
import sqlglot
from sqlglot import exp


def validate_sql(query):

    # Remove unnecessary spaces
    query = query.strip()

    # Remove markdown formatting
    query = query.replace("```sql", "").replace("```", "").strip()

    try:
        # Parse SQL using MySQL dialect
        parsed_queries = sqlglot.parse(query, read="mysql")

        # Remove empty statements
        parsed_queries = [
            sql for sql in parsed_queries if sql is not None
        ]

        # Allow only one SQL statement
        if len(parsed_queries) != 1:
            raise ValueError("Only one SQL statement is allowed!")

        parsed_query = parsed_queries[0]

        # Allow only SELECT queries
        if not isinstance(parsed_query, exp.Query):
            raise ValueError("Only SELECT queries are allowed!")

        # Reject SELECT INTO and other data-modifying constructs
        if parsed_query.find(exp.Into):
            raise ValueError("SELECT INTO operations are not allowed!")

        # Return validated SQL
        return parsed_query.sql(dialect="mysql")

    except sqlglot.errors.ParseError as error:
        raise ValueError(f"Invalid SQL syntax: {error}")


def execute_sql(query):

    connection = None
    cursor = None

    try:
        # Validate SQL before execution
        query = validate_sql(query)

        # Connect to MySQL
        connection = get_connection()

        if connection is None:
            return None

        # Create dictionary cursor
        cursor = connection.cursor(dictionary=True)

        # Execute validated query
        cursor.execute(query)

        # Fetch results
        results = cursor.fetchall()

        return results

    except Exception as error:
        print("SQL Execution Error:", error)
        return None

    finally:

        if cursor:
            cursor.close()

        if connection and connection.is_connected():
            connection.close()


if __name__ == "__main__":

    test_query = """
    SELECT city, COUNT(*) AS total_customers
    FROM customers
    GROUP BY city
    """

    print("\nTesting SQL Validation and Execution...")

    results = execute_sql(test_query)

    print("\nQuery Results:")

    if results:
        for row in results:
            print(row)
    else:
        print("No results found or query execution failed.")