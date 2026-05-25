import sqlite3

conn = sqlite3.connect('database/colleges.db')
cursor = conn.cursor()

cursor.execute("SELECT * FROM colleges")
rows = cursor.fetchall()

for row in rows:
    print(row)

conn.close()