import pytest
from backend import StudyCards

@pytest.fixture
def app():
    return StudyCards.__new__(StudyCards)

# Проверка хеширования пароля
def test_password_hash(app):
    password = "123456"
    salt = "aabbccdd"
    result = app._hash(password, salt)

    assert result != password
    assert len(result) == 64

# Проверка одинаковых паролей
def test_same_password(app):
    salt = "aabbccdd"

    assert app._hash("123456", salt) == app._hash("123456", salt)

# Проверка разных паролей
def test_different_passwords(app):
    salt = "aabbccdd"

    assert app._hash("123456", salt) != app._hash("654321", salt)


# Проверка доступа без авторизации
def test_guard(app):
    app.user_id = None

    with pytest.raises(ValueError):
        app._guard()
