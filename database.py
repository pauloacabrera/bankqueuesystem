# =========================================================
# DATABASE MODULE
# Banking Queue Management System
# =========================================================

import sqlite3
import os

# =========================================================
# CREATE DATABASE FOLDER
# =========================================================

os.makedirs("database", exist_ok=True)

# =========================================================
# CONNECT DATABASE
# =========================================================

conn = sqlite3.connect("database/bank.db")

cursor = conn.cursor()

# =========================================================
# USERS TABLE
# =========================================================

cursor.execute("""
CREATE TABLE IF NOT EXISTS users (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    username TEXT,
    password TEXT
)
""")

# =========================================================
# QUEUES TABLE
# =========================================================

cursor.execute("""
CREATE TABLE IF NOT EXISTS queues (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    queue_no TEXT,
    customer_name TEXT,
    service_type TEXT,
    priority TEXT,
    status TEXT
)
""")

# =========================================================
# CURRENT SERVING TABLE
# =========================================================

cursor.execute("""
CREATE TABLE IF NOT EXISTS current_serving (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    queue_no TEXT,
    customer_name TEXT
)
""")

# =========================================================
# DEFAULT ADMIN ACCOUNT
# =========================================================

cursor.execute("""
SELECT * FROM users
WHERE username='admin'
""")

admin = cursor.fetchone()

if not admin:

    cursor.execute("""
    INSERT INTO users (username, password)
    VALUES (?, ?)
    """, ("admin", "admin123"))

# =========================================================
# SAVE DATABASE
# =========================================================

conn.commit()
conn.close()

print("Database Ready")