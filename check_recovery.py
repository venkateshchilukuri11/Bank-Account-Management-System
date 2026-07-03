import sqlite3

conn = sqlite3.connect("bank.db")
cursor = conn.cursor()

cursor.execute("""
SELECT account_id,
       email,
       security_question,
       answer
FROM accounts
""")

rows = cursor.fetchall()

for row in rows:
    print(row)

conn.close()