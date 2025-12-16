import sqlite3

conn = sqlite3.connect("database.db")

conn.execute("""
CREATE TABLE admin (
    username TEXT,
    password TEXT
)
""")

conn.execute("""
CREATE TABLE employee (
    emp_id TEXT PRIMARY KEY,
    full_name TEXT,
    email TEXT,
    phone TEXT,
    department TEXT,
    designation TEXT,
    date_joined TEXT
)
""")

conn.execute("INSERT INTO admin VALUES ('sanjay','sanjay@1029')")

conn.commit()
conn.close()

print("Database created successfully")
