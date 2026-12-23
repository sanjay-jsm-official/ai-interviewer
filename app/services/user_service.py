from app.database.connection import get_db_connection
from app.services.auth import hash_password, verify_password


def register_user(name, email, password):
    conn = get_db_connection()
    cursor = conn.cursor()

    hashed_password = hash_password(password)

    try:
        cursor.execute(
            "INSERT INTO users (name, email, password) VALUES (%s, %s, %s)",
            (name, email, hashed_password)
        )
        conn.commit()
        return True
    except Exception as e:
        print("Registration error:", e)
        return False
    finally:
        cursor.close()
        conn.close()


def login_user(email, password):
    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)

    try:
        cursor.execute("SELECT * FROM users WHERE email = %s", (email,))
        user = cursor.fetchone()

        if user and verify_password(password, user["password"]):
            return user

        return None
    finally:
        cursor.close()
        conn.close()
