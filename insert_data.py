import sqlite3

conn = sqlite3.connect("database/sample.db")
cursor = conn.cursor()

cursor.execute("DELETE FROM students")
conn.commit()
conn.close()

print("Students table cleared")
