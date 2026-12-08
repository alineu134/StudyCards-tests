import json
import pytest
from unittest.mock import Mock
from backend import StudyCards
from transfer import preview_import


@pytest.fixture
def app(tmp_path):
    app = StudyCards.__new__(StudyCards)
    app.user_id = 1
    app._file_path = Mock(return_value=str(tmp_path / "set.json"))
    return app


# Создание файла для проверки
def create_file(app, data):
    with open(app._file_path(), "w", encoding="utf-8") as file:
        json.dump(data, file)


# Проверка корректного файла
def test_valid_import(app):
    data = {
        "title": "Английский",
        "cards": [{"question": "Cat", "answer": "Кошка"}]
    }
    create_file(app, data)

    result = preview_import(app)

    assert result["ok"] is True


# Проверка пустого названия
def test_empty_title(app):
    data = {
        "title": "",
        "cards": [{"question": "Cat", "answer": "Кошка"}]
    }
    create_file(app, data)

    result = preview_import(app)

    assert result["ok"] is False


# Проверка отсутствия карточек
def test_empty_cards(app):
    data = {"title": "Английский", "cards": []}
    create_file(app, data)

    result = preview_import(app)

    assert result["ok"] is False


# Проверка пустого вопроса
def test_empty_question(app):
    data = {
        "title": "Английский",
        "cards": [{"question": "", "answer": "Кошка"}]
    }
    create_file(app, data)

    result = preview_import(app)

    assert result["ok"] is False


# Проверка пустого ответа
def test_empty_answer(app):
    data = {
        "title": "Английский",
        "cards": [{"question": "Cat", "answer": ""}]
    }
    create_file(app, data)

    result = preview_import(app)

    assert result["ok"] is False


# Проверка размера файла
def test_large_file(app):
    with open(app._file_path(), "w", encoding="utf-8") as file:
        file.write("a" * 3000001)

    result = preview_import(app)

    assert result["ok"] is False
