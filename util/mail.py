import re

def is_invalid_email(email: str) -> bool:
    return not re.match(r"^[\w\.-]+@[\w\.-]+\.\w+$", email)