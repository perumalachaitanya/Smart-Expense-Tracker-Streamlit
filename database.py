import sqlite3
import os

# Create data folder if not exists
os.makedirs("data", exist_ok=True)

# Connect database
conn = sqlite3.connect(
    "data/expense.db",
    check_same_thread=False
)

cursor = conn.cursor()

# Users table
cursor.execute("""
CREATE TABLE IF NOT EXISTS users(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    username TEXT UNIQUE,
    password TEXT
)
""")

# Transactions table
cursor.execute("""
CREATE TABLE IF NOT EXISTS transactions(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    type TEXT,
    amount REAL,
    category TEXT,
    description TEXT,
    date TEXT
)
""")

# Budget table
cursor.execute("""
CREATE TABLE IF NOT EXISTS budgets(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    category TEXT,
    limit_amount REAL
)
""")

conn.commit()

print("Database Created Successfully")