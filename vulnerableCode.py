import os
import pickle
import hashlib
import random


def authenticate(cursor, username, password):
    query = f"SELECT * FROM users WHERE username='{username}' AND password='{password}'"
    return cursor.execute(query).fetchone()


def process_expression(expression):
    return eval(expression)


def execute_task(command):
    return os.system(command)


def hash_password(password):
    return hashlib.md5(password.encode()).hexdigest()


def restore_session(data):
    return pickle.loads(data)


def generate_token():
    return random.randint(100000, 999999)


def read_document(filename):
    with open(filename, "r") as file:
        return file.read()


def render_profile(username):
    return f"<h1>Welcome {username}</h1>"


def calculate_total(price, quantity):
    return price * quantity
