
# from db_connection import get_connection


# def get_database_schema():

#     connection = get_connection()

#     if connection is None:
#         return None

#     cursor = connection.cursor(dictionary=True)

#     schema = {}

#     try:
#         # Get all table names
#         cursor.execute("SHOW TABLES")
#         tables = cursor.fetchall()

#         for table_row in tables:

#             table_name = list(table_row.values())[0]

#             # Get column information
#             cursor.execute(f"DESCRIBE `{table_name}`")
#             columns = cursor.fetchall()

#             schema[table_name] = {
#                 "columns": [
#                     {
#                         "name": column["Field"],
#                         "type": column["Type"],
#                         "key": column["Key"]
#                     }
#                     for column in columns
#                 ]
#             }

#         # Get foreign key relationships
#         cursor.execute("""
#             SELECT
#                 TABLE_NAME,
#                 COLUMN_NAME,
#                 REFERENCED_TABLE_NAME,
#                 REFERENCED_COLUMN_NAME
#             FROM INFORMATION_SCHEMA.KEY_COLUMN_USAGE
#             WHERE TABLE_SCHEMA = DATABASE()
#             AND REFERENCED_TABLE_NAME IS NOT NULL
#         """)

#         relationships = cursor.fetchall()

#         schema["relationships"] = relationships

#         return schema

#     finally:
#         cursor.close()
#         connection.close()


# if __name__ == "__main__":

#     database_schema = get_database_schema()

#     if database_schema:

#         print("\nDATABASE SCHEMA\n")

#         for table, details in database_schema.items():

#             if table == "relationships":
#                 continue

#             print(f"\nTable: {table}")

#             for column in details["columns"]:
#                 print(
#                     f"  {column['name']} | "
#                     f"{column['type']} | "
#                     f"Key: {column['key']}"
#                 )

#         print("\nTABLE RELATIONSHIPS\n")

#         for relationship in database_schema["relationships"]:
#             print(
#                 f"{relationship['TABLE_NAME']}."
#                 f"{relationship['COLUMN_NAME']} -> "
#                 f"{relationship['REFERENCED_TABLE_NAME']}."
#                 f"{relationship['REFERENCED_COLUMN_NAME']}"
#             )



from db_connection import get_connection


def get_database_schema():

    connection = get_connection()

    if connection is None:
        return None

    cursor = connection.cursor(dictionary=True)

    schema = {}

    try:
        # Get all tables
        cursor.execute("SHOW TABLES")
        tables = cursor.fetchall()

        for table_row in tables:

            table_name = list(table_row.values())[0]

            # Get column information
            cursor.execute(f"DESCRIBE `{table_name}`")
            columns = cursor.fetchall()

            schema[table_name] = []

            for column in columns:

                column_info = {
                    "name": column["Field"],
                    "type": column["Type"],
                    "key": column["Key"]
                }

                schema[table_name].append(column_info)

        # Get foreign key relationships
        cursor.execute("""
            SELECT
                TABLE_NAME,
                COLUMN_NAME,
                REFERENCED_TABLE_NAME,
                REFERENCED_COLUMN_NAME
            FROM INFORMATION_SCHEMA.KEY_COLUMN_USAGE
            WHERE TABLE_SCHEMA = DATABASE()
            AND REFERENCED_TABLE_NAME IS NOT NULL
        """)

        relationships = cursor.fetchall()

        return {
            "tables": schema,
            "relationships": relationships
        }

    finally:
        cursor.close()
        connection.close()


if __name__ == "__main__":

    database_schema = get_database_schema()



    print("\nDYNAMIC DATABASE SCHEMA\n")

    if database_schema:

        for table, columns in database_schema["tables"].items():

            print(f"\nTable: {table}")

            for column in columns:
                print(
                    f"  {column['name']} | "
                    f"{column['type']} | "
                    f"Key: {column['key']}"
                )

        print("\nTABLE RELATIONSHIPS")

        for relation in database_schema["relationships"]:
            print(
                f"{relation['TABLE_NAME']}."
                f"{relation['COLUMN_NAME']} -> "
                f"{relation['REFERENCED_TABLE_NAME']}."
                f"{relation['REFERENCED_COLUMN_NAME']}"
            )

