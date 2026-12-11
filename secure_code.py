import hashlib
import secrets
import json
import html


def find_user(cursor, username):
    query = "SELECT * FROM users WHERE username = ?"
    return cursor.execute(query, (username,)).fetchone()


def hash_password(password):
    salt = secrets.token_bytes(16)
    digest = hashlib.scrypt(
        password.encode(),
        salt=salt,
        n=16384,
        r=8,
        p=1
    )
    return salt.hex(), digest.hex()


def restore_session(data):
    return json.loads(data)


def generate_token():
    return secrets.token_urlsafe(32)


def render_profile(username):
    return f"<h1>Welcome {html.escape(username)}</h1>"


def calculate_total(price, quantity):
    if price < 0 or quantity < 0:
        raise ValueError("Invalid input")
    return price * quantity


def calculate_discount(price, percentage):
    if not 0 <= percentage <= 100:
        raise ValueError("Invalid discount")
    return price * (1 - percentage / 100)


def filter_active_users(users):
    return [
        user for user in users
        if user.get("active", False)
    ]


def calculate_average(values):
    return sum(values) / len(values) if values else 0
