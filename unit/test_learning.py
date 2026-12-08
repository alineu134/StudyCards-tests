from common import normalized


# Проверка регистра букв
def test_lowercase():
    assert normalized("CAT") == "cat"


# Проверка пробелов по краям
def test_spaces():
    assert normalized("  Cat  ") == "cat"


# Проверка лишних пробелов между словами
def test_multiple_spaces():
    assert normalized("Good   morning") == "good morning"


# Проверка одинаковых ответов
def test_equal_answers():
    assert normalized("Кошка") == normalized("кошка")


# Проверка разных ответов
def test_different_answers():
    assert normalized("Кошка") != normalized("Собака")
