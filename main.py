from db_connection import DbConnection
from InquirerPy import inquirer
import login

connection = DbConnection()
connection.insert_test_data()

action_map = {
    "Create user": "create_user",
    "Login": "login",
    "Exit": "exit"
}
choice = inquirer.select(message="Choice action", choices=action_map.keys()).execute()

action = action_map[choice]

match action:
    case "login":
        login.login(connection)
    case "create_user":
        print("create user")
    case "exit":
        print("Byee!")
        quit()