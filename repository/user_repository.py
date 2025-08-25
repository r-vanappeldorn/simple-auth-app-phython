import sqlite3
import bcrypt
from model.user import User

class UserRepository:
    def __init__(self, cursor: sqlite3.Cursor, conn: sqlite3.Connection):
        self._cursor  = cursor
        self._conn = conn

    def get_user(self, username: str, password: str) -> None | User:
        user_result = self._cursor.execute(
            "SELECT user_id, username, email, password FROM users WHERE username = ?",
            (username,)
        ).fetchone()

        if user_result is None:
            return None
        
        stored_hash = user_result[3]

        if isinstance(stored_hash, str):
            stored_hash.encode('utf-8')
        
        if not bcrypt.checkpw(password.encode('utf-8'), stored_hash):
            return None
        
        return User(user_result[0], user_result[1], user_result[2], password)
    
    def create_user(self, username: str, email: str, password: str):
        user_result = self._cursor.execute(
            "SELECT user_id, username, email, password FROM users WHERE username = ?",
            (username,)
        ).fetchone()

        if user_result != None:
            return None
        
        hashed_password = bcrypt.hashpw(password.encode("utf-8"), bcrypt.gensalt())

        inserted_user_result = self._cursor.execute(
            "INSERT INTO users(username, email, password) VALUES (?, ?, ?)"
            " RETURNING user_id, username, email",
            (username, email, hashed_password,)
        ).fetchone()

        self._conn.commit()

        return User(inserted_user_result[0], inserted_user_result[1], inserted_user_result[2], password)