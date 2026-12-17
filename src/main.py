from sql_generator import generate_sql, explain_sql
from sql_executor import execute_sql


def run_query():

    print("\n===================================")
    print("   NATURAL LANGUAGE TO SQL SYSTEM")
    print("===================================")

    # Take input from user
    question = input("\nEnter your question: ")

    try:
        # Generate SQL using Gemini
        print("\nGenerating SQL query...")

        sql_query = generate_sql(question)

        print("\nGenerated SQL:")
        print(sql_query)

        # Execute SQL in MySQL
        print("\nExecuting query...")

        results = execute_sql(sql_query)

        # Display results
        print("\nQuery Results:")

        if results:
            for row in results:
                print(row)
        else:
            print("No results found or query execution failed.")

    except Exception as error:
        print("\nError:", error)


if __name__ == "__main__":
    run_query()
    print("\nSQL EXPLANATION:")

explanation = explain_sql(run_query)

print(explanation)