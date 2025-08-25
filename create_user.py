from util.mail import is_invalid_email
from repository.user_repository import UserRepository
from db_connection import DbConnection
from model.user import User

def create_user(connection: DbConnection):

    while True:
        username = input("username: ")

        while True:
            email = input("email: ")
            if not is_invalid_email(email):
                break
            print("invalid email provided")

        while True:
            password = input("password: ")
            if len(password) >= 9:
                break
            print("password must contain atleast 9 characters")

        user_repository = UserRepository(connection.cursor, connection.conn)

        user = user_repository.create_user(username, email, password)
        
        if isinstance(user, User):
            break
        print("user with username {} already exists".format(username))

    print("user created")
