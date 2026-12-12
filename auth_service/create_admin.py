import sqlite3
import re
from getpass import getpass

from auth_service.database import init_db, create_user
from auth_service.security import hash_password


def main():

    init_db()

    username = input("Admin username: ").strip()
    password = getpass("Admin password: ")

    if not re.fullmatch(r"[a-zA-Z0-9_]{3,50}", username):
        print("Invalid username.")
        return

    if not 8 <= len(password) <= 128:
        print("Password must contain 8 to 128 characters.")
        return

    try:
        user_id = create_user(
            username,
            hash_password(password),
            role="admin"
        )

        print("Administrator created successfully.")
        print("User ID:", user_id)
        print("Username:", username)
        print("Role: admin")

    except sqlite3.IntegrityError:
        print("Username already exists.")


if __name__ == "__main__":
    main()
