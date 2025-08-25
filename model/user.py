import re

class User:
    def __init__(self, username: str, email: str, password: str, user_id: int | None = None):
        self._user_id = user_id
        self._email = email
        self._username = username
        self._password = password

    @property
    def user_id(self) -> int:
        return self._user_id

    @property
    def username(self) -> str:
        return self._username
    
    @property
    def email(self) -> str:
        return self._email

    @property
    def password(self) -> str:
        return self._password

    @username.setter
    def username(self, username):
        if not username:
            return ValueError("username can not be empty")

        return self

    @email.setter
    def email(self, email):
        if not email:
            return ValueError("email can not be empty")

        if not re.match(r"^[\w\.-]+@[\w\.-]+\.\w+$", email):
            raise ValueError(f"Invalid email address: {email}")

        return self

    @password.setter
    def password(self, password):
        if not password:
            return ValueError("password can not be empty")

        return self

    def __str__(self) -> str:
        return (
            f"User{{"
            f"user_id='{self.user_id}', "
            f"username='{self.username}', "
            f"email='{self.email}', "
            f"password='{self.password}', "
            f"}}"
        )