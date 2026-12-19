# Task 3: Read users from CSV file and insert into SQLite database

import csv
import sqlite3

# 1. Create database and table
conn = sqlite3.connect("users.db")
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS users (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT,
    email TEXT
)
""")

# 2. Read CSV file and insert each row
with open("users.csv", "r") as file:
    reader = csv.DictReader(file)
    for row in reader:
        cursor.execute("INSERT INTO users (name, email) VALUES (?, ?)", (row["name"], row["email"]))

conn.commit()
print("Data inserted successfully")

# 3. Check the data
cursor.execute("SELECT * FROM users")
for row in cursor.fetchall():
    print(row)

conn.close()
