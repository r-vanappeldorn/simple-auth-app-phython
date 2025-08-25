from db_connection import DbConnection
from repository.user_repository import UserRepository

connection = DbConnection()
connection.insert_test_data()

username = input("Enter your username: ")
password = input("Enter your password: ")

user_repository = UserRepository(connection.cursor, connection.conn)

user = user_repository.get_user(
    username,
    password
)

print(user)