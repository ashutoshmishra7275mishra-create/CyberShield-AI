import mysql.connector

conn = mysql.connector.connect(
    host="localhost",
    user="root",
    password="Ashutosh7275",
    database="dataleak"
)

cursor = conn.cursor()

cursor.execute("""
SELECT username, query_count, data_downloaded
FROM user_logs
WHERE query_count > 100
OR data_downloaded > 1000
""")

print("Potential Data Leaks:\n")

for row in cursor.fetchall():
    print(row)

conn.close()