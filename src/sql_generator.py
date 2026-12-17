import os
import time
from dotenv import load_dotenv
from google import genai
from schema import get_database_schema

# Load environment variables
load_dotenv()

# Initialize Gemini client
client = genai.Client(
    api_key=os.getenv("GEMINI_API_KEY")
)


# ==========================================
# 1. BUILD SQL GENERATION PROMPT
# ==========================================

def build_prompt(question):

    # Fetch database schema dynamically from MySQL
    database_schema = get_database_schema()

    if not database_schema:
        raise Exception("Unable to fetch database schema!")

    schema_text = str(database_schema)

    prompt = f"""
    You are an expert MySQL query generator.

    Convert the user's natural language question
    into a valid MySQL query.

    DATABASE SCHEMA:
    {schema_text}

    RULES:
    1. Generate only MySQL-compatible SQL.
    2. Use only the tables and columns provided.
    3. Use correct JOIN conditions based on relationships.
    4. Generate only SELECT queries.
    5. Never generate INSERT, UPDATE, DELETE, DROP
       or other modification queries.
    6. Do not explain the query.
    7. Return only SQL without markdown formatting.
    8. Do not invent table or column names.

    USER QUESTION:
    {question}
    """

    return prompt


# ==========================================
# 2. GENERATE SQL QUERY USING GEMINI
# ==========================================

def generate_sql(question):

    prompt = build_prompt(question)

    response = client.models.generate_content(
        model="gemini-3.5-flash-lite",
        contents=prompt
    )

    if not response.text:
        raise Exception("Gemini did not generate a SQL query!")

    return response.text.strip()


# ==========================================
# 3. AI-POWERED SQL EXPLANATION
# ==========================================

def explain_sql(query):

    prompt = f"""
    You are an expert SQL teacher.

    Explain the following MySQL query in simple English.

    Explain:
    1. What information the query retrieves.
    2. Which tables are used.
    3. How JOIN, WHERE, GROUP BY and ORDER BY work.
    4. What the final result represents.

    SQL Query:
    {query}

    Give a clear, beginner-friendly explanation.
    """

    # Retry up to 3 times if Gemini is temporarily unavailable
    for attempt in range(3):

        try:

            response = client.models.generate_content(
                model="gemini-3.5-flash-lite",
                contents=prompt
            )

            if not response.text:
                return "Gemini could not generate an explanation."

            return response.text.strip()

        except Exception as error:

            error_message = str(error).upper()

            if "503" in error_message or "UNAVAILABLE" in error_message:

                print(
                    f"Gemini is busy. Retrying... "
                    f"({attempt + 1}/3)"
                )

                time.sleep(3)

            else:

                return f"Unable to explain SQL query: {error}"

    return "Gemini is currently unavailable. Please try again later."


# ==========================================
# 4. TEST SQL GENERATION AND EXPLANATION
# ==========================================

if __name__ == "__main__":

    question = "Which city has the highest revenue?"

    print("\nFetching database schema...")

    sql_query = generate_sql(question)

    print("\nUser Question:")
    print(question)

    print("\nGenerated SQL Query:")
    print(sql_query)

    print("\nSQL Explanation:")

    explanation = explain_sql(sql_query)

    print(explanation)