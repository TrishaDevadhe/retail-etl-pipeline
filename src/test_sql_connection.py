
import pyodbc

connection_string = (
    "DRIVER={ODBC Driver 18 for SQL Server};"
    "SERVER=localhost;"
    "DATABASE=retail_ops_db;"
    "Trusted_Connection=yes;"
    "TrustServerCertificate=yes;"
)

try:
    connection = pyodbc.connect(connection_string)
    cursor = connection.cursor()

    cursor.execute("SELECT DB_NAME()")
    print("Connected Database:", cursor.fetchone()[0])

    cursor.execute("""
        SELECT TABLE_NAME
        FROM INFORMATION_SCHEMA.TABLES
        WHERE TABLE_TYPE = 'BASE TABLE'
        ORDER BY TABLE_NAME
    """)

    print("\nAvailable Tables:")
    for row in cursor.fetchall():
        print("-", row[0])

    connection.close()
    print("\nSQL Server connection successful!")

except Exception as e:
    print("Connection failed:", e)
