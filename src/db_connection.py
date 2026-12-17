
import mysql.connector
from dotenv import load_dotenv
import os

# Load database credentials from .env
load_dotenv()

def get_connection():
    try:
        connection = mysql.connector.connect(
            host=os.getenv("DB_HOST"),
            port=int(os.getenv("DB_PORT")),
            user=os.getenv("DB_USER"),
            password=os.getenv("DB_PASSWORD"),
            database=os.getenv("DB_NAME")
        )

        if connection.is_connected():
            print("MySQL Database Connected Successfully!")
            return connection

    except mysql.connector.Error as error:
        print("Database connection failed:", error)

    return None


if __name__ == "__main__":
    connection = get_connection()

    if connection:
        cursor = connection.cursor()
        # Display first 5 customers
        cursor.execute("SELECT * FROM customers LIMIT 5")

        print("\nFirst 5 Customers:")
        for row in cursor.fetchall():
           print(row)

        cursor.close()
        connection.close()
        print("\nDatabase connection closed.")
