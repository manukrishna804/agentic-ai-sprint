import sqlite3

conn = sqlite3.connect("checkpoints.db")
cursor = conn.cursor()

print("\n--- DATABASE TABLES ---")

cursor.execute("""
    SELECT name
    FROM sqlite_master
    WHERE type='table'
""")

tables = cursor.fetchall()

for table in tables:
    print(table[0])

print("\n--- CHECKPOINT COUNT ---")

cursor.execute("SELECT COUNT(*) FROM checkpoints")
count = cursor.fetchone()[0]

print("Total checkpoints:", count)

conn.close()