from db_connection import DbConnection
from InquirerPy import inquirer
import login
import create_user

connection = DbConnection()
connection.insert_test_data()

action_map = {
    "Create user": "create_user",
    "Login": "login",
    "Exit": "exit"
}
choice = inquirer.select(message="Choice action", choices=action_map.keys()).execute()

match action_map[choice]:
    case "login":
        login.login(connection)
    case "create_user":
        create_user.create_user(connection)
    case "exit":
        print("Byee!")
        quit()