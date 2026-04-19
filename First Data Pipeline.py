# First Data Pipeline attempt.

import pyodbc

conn = pyodbc.connect(
    "Driver={ODBC Driver 18 for SQL Server};"
    "Server=tcp:george-sandboxserver.database.windows.net,1433;"
    "Database=SandboxDB;"
    "Uid=sandboxadmin;"
    "Pwd=Sleek5.Overspend7.Posh9.Isolated3.Fiber0;"
    "Encrypt=yes;"
    "TrustServerCertificate=no;"
    "Connection Timeout=30;"
)

cursor = conn.cursor()

cursor.execute("SELECT * FROM dbo.marketplace_items")

rows = cursor.fetchall()

for row in rows:
    print(row)

cursor.close()
conn.close()



