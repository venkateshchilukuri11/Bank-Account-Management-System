import sqlite3

DATABASE_NAME = "bank.db"


def connect_db():
    conn = sqlite3.connect(DATABASE_NAME)
    cursor = conn.cursor()
    return conn, cursor


def create_tables():
    conn, cursor = connect_db()

    # Accounts Table
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS accounts (
    account_id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    email TEXT UNIQUE NOT NULL,
    phone TEXT NOT NULL,
    pin TEXT NOT NULL,
    balance REAL DEFAULT 0,
    upi TEXT,
    security_question TEXT,
    answer TEXT
)
""")

    # Transactions Table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS transactions (
            transaction_id INTEGER PRIMARY KEY AUTOINCREMENT,
            account_id INTEGER,
            transaction_type TEXT,
            amount REAL,
            date_time TEXT,
            FOREIGN KEY(account_id) REFERENCES accounts(account_id)
        )
    """)

    conn.commit()
    conn.close()