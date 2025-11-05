import sqlite3
from werkzeug.security import generate_password_hash

def init_db(path):
    conn = sqlite3.connect(path)
    cur = conn.cursor()
    cur.execute('''CREATE TABLE IF NOT EXISTS users (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        username TEXT UNIQUE NOT NULL,
        password_hash TEXT NOT NULL
    )''')
    conn.commit()
    conn.close()


def seed_user(path, username, password):
    conn = sqlite3.connect(path)
    cur = conn.cursor()
    cur.execute('SELECT COUNT(*) FROM users WHERE username=?', (username,))
    if cur.fetchone()[0] == 0:
        cur.execute(
            'INSERT INTO users (username, password_hash) VALUES (?, ?)',
            (username, generate_password_hash(password))
        )
        conn.commit()
    conn.close()
