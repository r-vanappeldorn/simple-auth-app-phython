import sqlite3
import bcrypt

class DbConnection:
    def __init__(self):
        self._conn  = sqlite3.connect("database.db")
        self._cursor = self._conn.cursor()

    @property
    def conn(self):
        return self._conn

    @property
    def cursor(self):
        return self._cursor

    def insert_test_data(self):
        self._cursor.execute(""" 
CREATE TABLE IF NOT EXISTS users (
    user_id INTEGER PRIMARY KEY AUTOINCREMENT,
    username TEXT NOT NULL,
    email TEXT NOT NULL,
    password TEXT NOT NULL
)
                             """)

        testUsers = [
            {
                "username": "Rajeev",
                "email": "rvanappedorn@gmail.com",
                "password": "hello1234test",
            },
            {
                "username": "Test user 2",
                "email": "testuser2@gmail.com",
                "password": "helloikbentest2",
            },
            {
                "username": "Test user 3",
                "email": "testuser3@gmail.com",
                "password": "helloikbentest3",
            },
            {
                "username": "Test user 4",
                "email": "testuser4@gmail.com",
                "password": "helloikbentest4",
            },
        ]

        for user in testUsers:
            hashedPassword = bcrypt.hashpw(user["password"].encode("utf-8"), bcrypt.gensalt())
            self._cursor.execute(
                "INSERT INTO users(username, email, password) VALUES (?, ?, ?)",
                (user["username"], user["email"], hashedPassword)
            )

        self._conn.commit();