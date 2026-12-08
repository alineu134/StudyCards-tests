import pytest
from unittest.mock import Mock
from backend import StudyCards
from sets import save_set

@pytest.fixture
def app():
    app = StudyCards.__new__(StudyCards)
    app.user_id = 1
    app.db = Mock()
    return app

# Проверка пустого названия
def test_empty_title(app):
    cards = [{"question": "Cat", "answer": "Кошка"}]
    result = save_set(app, "", "", cards)

    assert result["ok"] is False

# Проверка названия из пробелов
def test_spaces_title(app):
    cards = [{"question": "Cat", "answer": "Кошка"}]
    result = save_set(app, "   ", "", cards)

    assert result["ok"] is False

# Проверка набора без карточек
def test_empty_cards(app):
    result = save_set(app, "Английский", "", [])

    assert result["ok"] is False

# Проверка пустого вопроса
def test_empty_question(app):
    cards = [{"question": "", "answer": "Кошка"}]
    result = save_set(app, "Английский", "", cards)

    assert result["ok"] is False

# Проверка пустого ответа
def test_empty_answer(app):
    cards = [{"question": "Cat", "answer": ""}]
    result = save_set(app, "Английский", "", cards)
    assert result["ok"] is False
