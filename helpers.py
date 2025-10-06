import random
import string


def generate_random_string(length):
    alphabet = string.ascii_lowercase + string.digits
    random_string = ''.join(random.choice(alphabet) for i in range(length))
    return random_string


def unique_email(domain="mail.ru"):
    return f"auto_{generate_random_string(12)}@{domain}"
