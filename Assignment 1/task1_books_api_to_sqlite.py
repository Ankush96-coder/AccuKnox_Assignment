# Task 1: Fetch books from API, store in SQLite, and display

import requests
import sqlite3

# 1. Fetch data from API
url = "https://openlibrary.org/search.json?q=python&limit=10"
response = requests.get(url)
data = response.json()

# 2. Create database and table
conn = sqlite3.connect("books.db")
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS books (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    title TEXT,
    author TEXT,
    year INTEGER
)
""")

# 3. Insert books into table
for book in data["docs"]:
    title = book.get("title")
    author = book.get("author_name", ["Unknown"])[0]
    year = book.get("first_publish_year")

    cursor.execute("INSERT INTO books (title, author, year) VALUES (?, ?, ?)", (title, author, year))

conn.commit()

# 4. Display data from database
cursor.execute("SELECT * FROM books")
rows = cursor.fetchall()

for row in rows:
    print(row)

conn.close()
