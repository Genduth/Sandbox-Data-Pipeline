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

hats = [
    ("Shark Head", "Hat"),
    ("Santa Hat 2024", "Hat"),
    ("Easter Bonnet 2026", "Hat")
]

cursor.executemany(
    "INSERT INTO dbo.marketplace_items (item_name, item_type) VALUES (?, ?)",
    hats
)

conn.commit()

cursor.execute("SELECT * FROM dbo.marketplace_items")
rows = cursor.fetchall()

for row in rows:
    print(row)

cursor.close()
conn.close()
