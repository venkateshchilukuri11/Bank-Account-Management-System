from datetime import datetime
from database import connect_db


def create_account(name, email, phone, pin, question, answer):
    try:
        conn, cursor = connect_db()

        cursor.execute("""
            INSERT INTO accounts
            (name, email, phone, pin, security_question, answer)
            VALUES (?, ?, ?, ?, ?, ?)
        """, (name, email, phone, pin, question, answer))

        conn.commit()
        conn.close()

        return True

    except Exception as e:
        print(e)
        return False


def view_accounts():

    conn, cursor = connect_db()

    cursor.execute("SELECT * FROM accounts")

    accounts = cursor.fetchall()

    conn.close()

    return accounts

def deposit(account_id, amount):

    conn, cursor = connect_db()

    cursor.execute(
        "SELECT balance FROM accounts WHERE account_id=?",
        (account_id,)
    )

    account = cursor.fetchone()

    if account is None:
        conn.close()
        return False

    new_balance = account[0] + float(amount)

    cursor.execute(
        "UPDATE accounts SET balance=? WHERE account_id=?",
        (new_balance, account_id)
    )

    # Current Date & Time
    current_time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    # Save Transaction
    cursor.execute("""
        INSERT INTO transactions
        (account_id, transaction_type, amount, date_time)
        VALUES (?, ?, ?, ?)
    """, (
        account_id,
        "Deposit",
        amount,
        current_time
    ))

    conn.commit()
    conn.close()

    return True

def withdraw(account_id, amount):

    conn, cursor = connect_db()

    cursor.execute(
        "SELECT balance FROM accounts WHERE account_id=?",
        (account_id,)
    )

    account = cursor.fetchone()

    if account is None:
        conn.close()
        return "Account Not Found"

    current_balance = account[0]

    if current_balance < float(amount):
        conn.close()
        return "Insufficient Balance"

    new_balance = current_balance - float(amount)

    cursor.execute(
        "UPDATE accounts SET balance=? WHERE account_id=?",
        (new_balance, account_id)
    )

    # Current Date & Time
    current_time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    # Save Transaction
    cursor.execute("""
        INSERT INTO transactions
        (account_id, transaction_type, amount, date_time)
        VALUES (?, ?, ?, ?)
    """, (
        account_id,
        "Withdraw",
        amount,
        current_time
    ))

    conn.commit()
    conn.close()

    return "Success"

def get_transactions(account_id):

    conn, cursor = connect_db()

    cursor.execute("""
        SELECT transaction_type, amount, date_time
        FROM transactions
        WHERE account_id=?
        ORDER BY transaction_id DESC
    """, (account_id,))

    transactions = cursor.fetchall()

    conn.close()

    return transactions

def delete_account(account_id):

    conn, cursor = connect_db()

    # Check if account exists
    cursor.execute(
        "SELECT * FROM accounts WHERE account_id=?",
        (account_id,)
    )

    account = cursor.fetchone()

    if account is None:
        conn.close()
        return False

    # Delete transactions first
    cursor.execute(
        "DELETE FROM transactions WHERE account_id=?",
        (account_id,)
    )

    # Delete account
    cursor.execute(
        "DELETE FROM accounts WHERE account_id=?",
        (account_id,)
    )

    conn.commit()
    conn.close()

    return True

def recover_account(email, answer):

    conn, cursor = connect_db()

    cursor.execute("""
        SELECT account_id,
               name,
               phone,
               balance,
               security_question
        FROM accounts
        WHERE email=? AND answer=?
    """, (email, answer))

    account = cursor.fetchone()

    conn.close()

    return account

def login(email, pin):

    conn, cursor = connect_db()

    cursor.execute("""
        SELECT account_id, name
        FROM accounts
        WHERE email=? AND pin=?
    """, (email, pin))

    user = cursor.fetchone()

    conn.close()

    return user