import sqlite3
import os
import hashlib
import hmac
import secrets
from pathlib import Path
from contextlib import contextmanager

DB_PATH = Path(os.getenv('SMARTDOC_DB', '/data/smartdoc.db' if Path('/data').is_dir() else 'smartdoc.db'))


@contextmanager
def connect():
    connection = sqlite3.connect(DB_PATH, timeout=10)
    try:
        connection.execute('PRAGMA foreign_keys = ON')
        connection.row_factory = sqlite3.Row
        with connection:
            yield connection
    finally:
        connection.close()


def init_db():
    with connect() as db:
        db.execute('''CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY,
            name TEXT NOT NULL,
            email TEXT NOT NULL UNIQUE,
            salt TEXT NOT NULL,
            password_hash TEXT NOT NULL
        )''')
        db.execute('''CREATE TABLE IF NOT EXISTS history (
            id INTEGER PRIMARY KEY,
            user_id INTEGER NOT NULL REFERENCES users(id),
            filename TEXT NOT NULL,
            category TEXT NOT NULL,
            keywords TEXT NOT NULL,
            summary TEXT NOT NULL,
            method TEXT NOT NULL,
            created_at TEXT DEFAULT CURRENT_TIMESTAMP
        )''')


def hash_password(password, salt):
    return hashlib.pbkdf2_hmac('sha256', password.encode(), bytes.fromhex(salt), 600000).hex()


def register(name, email, password):
    email = email.strip().lower()
    if not name.strip() or '@' not in email or len(password) < 8:
        raise ValueError('Enter your name, a valid email and a password of at least 8 characters.')
    salt = secrets.token_hex(16)
    try:
        with connect() as db:
            db.execute('INSERT INTO users (name, email, salt, password_hash) VALUES (?, ?, ?, ?)',
                       (name.strip(), email, salt, hash_password(password, salt)))
    except sqlite3.IntegrityError:
        raise ValueError('This email is already registered.')


def login(email, password):
    with connect() as db:
        user = db.execute('SELECT * FROM users WHERE email = ?', (email.strip().lower(),)).fetchone()
    if user and hmac.compare_digest(user['password_hash'], hash_password(password, user['salt'])):
        return {'id': user['id'], 'name': user['name'], 'email': user['email']}
    return None


def save_history(user_id, filename, category, keywords, summary, method):
    with connect() as db:
        db.execute('INSERT INTO history (user_id, filename, category, keywords, summary, method) VALUES (?, ?, ?, ?, ?, ?)',
                   (user_id, filename, category, ', '.join(keywords), summary, method))


def get_history(user_id):
    with connect() as db:
        return db.execute('SELECT * FROM history WHERE user_id = ? ORDER BY id DESC', (user_id,)).fetchall()


def delete_history(user_id, history_id):
    with connect() as db:
        db.execute('DELETE FROM history WHERE user_id = ? AND id = ?', (user_id, history_id))
