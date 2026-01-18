import sqlite3
import os

DB_PATH = "database/sample.db"

# Ensure database folder exists
os.makedirs("database", exist_ok=True)

# Create database connection
conn = sqlite3.connect(DB_PATH)
cursor = conn.cursor()

# Create tables
cursor.execute("""
CREATE TABLE students (
    id INTEGER PRIMARY KEY,
    name TEXT,
    marks INTEGER,
    department TEXT
);
""")

cursor.execute("""
CREATE TABLE courses (
    course_id INTEGER PRIMARY KEY,
    course_name TEXT,
    credits INTEGER
);
""")

conn.commit()
conn.close()

print("✅ SQLite database created successfully.")
