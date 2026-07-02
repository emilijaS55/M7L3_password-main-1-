import string
from password.new_password import generate_password


def test_password_characters():
    """Тест, что при генерации используются только допустимые символы"""
    valid_characters = (
        string.ascii_letters +
        string.digits +
        string.punctuation
    )
    password = generate_password(100)

    for char in password:
        assert char in valid_characters


def test_password_length():
    """Проверка длины пароля"""
    for length in [1, 5, 8, 12, 20, 50]:
        password = generate_password(length)
        assert len(password) == length


def test_passwords_are_different():
    """Два подряд сгенерированных пароля обычно отличаются"""
    password1 = generate_password()
    password2 = generate_password()

    assert password1 != password2