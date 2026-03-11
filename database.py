import sqlite3

conn = sqlite3.connect("users.db")
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS users(
username TEXT,
password TEXT
)
""")

conn.commit()


def register_user(username, password):
    cursor.execute(
        "INSERT INTO users VALUES (?,?)",
        (username, password)
    )
    conn.commit()


def validate_user(username, password):
    cursor.execute(
        "SELECT * FROM users WHERE username=? AND password=?",
        (username, password)
    )

    return cursor.fetchone()