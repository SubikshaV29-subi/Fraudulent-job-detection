import bcrypt
from db import create_user, get_user


def hash_password(password: str) -> str:
    salt = bcrypt.gensalt()
    return bcrypt.hashpw(password.encode(), salt).decode()


def verify_password(password: str, password_hash: str) -> bool:
    try:
        return bcrypt.checkpw(password.encode(), password_hash.encode())
    except Exception:
        return False


def register_user(username: str, email: str, password: str):
    if not username or not email or not password:
        return False, "All fields are required."
    if len(username) < 3:
        return False, "Username must be at least 3 characters."
    if "@" not in email or "." not in email:
        return False, "Please enter a valid email."
    if len(password) < 6:
        return False, "Password must be at least 6 characters."

    pw_hash = hash_password(password)
    user_id = create_user(username, email, pw_hash)

    if user_id is None:
        return False, "Username or email already exists."
    return True, "Account created successfully! Please log in."


def login_user(username: str, password: str):
    if not username or not password:
        return False, "Please enter username and password."

    user = get_user(username)
    if user is None:
        return False, "Invalid username or password."

    user_id, uname, email, pw_hash = user
    if not verify_password(password, pw_hash):
        return False, "Invalid username or password."

    return True, {"id": user_id, "username": uname, "email": email}