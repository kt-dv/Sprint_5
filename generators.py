import random
import string


def generate_email():
    name = "test"
    surname = "user"
    cohort = "52"
    numbers = "".join(random.choices(string.digits, k=3))
    return f"{name}_{surname}_{cohort}_{numbers}@yandex.ru"


def generate_password(length=6):
    characters = string.ascii_letters + string.digits
    return "".join(random.choices(characters, k=length))
