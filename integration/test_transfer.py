import json
import pytest
from unittest.mock import Mock

# Подготовка файла и пользователя
@pytest.fixture
def file_path(app, tmp_path):
    app.register("student", "123456")
    path = tmp_path / "set.json"
    data = {
        "title": "Английский",
        "description": "Животные",
        "cards": [{"question": "Cat", "answer": "Кошка"}]
    }
    path.write_text(json.dumps(data), encoding="utf-8")
    app._file_path = Mock(return_value=str(path))
    return path

# Проверка экспорта
def test_export_set(app, file_path):
    cards = [{"question": "Cat", "answer": "Кошка"}]
    result = app.save_set("Английский", "Животные", cards)
    result = app.export_set(result["set_id"])
    assert result["ok"] is True
    data = json.loads(file_path.read_text(encoding="utf-8"))
    assert data["title"] == "Английский"
    assert data["description"] == "Животные"
    assert data["cards"] == cards

# Проверка импорта
def test_import_set(app, file_path):
    result = app.import_set()
    assert result["ok"] is True
    saved = app.get_set(result["set_id"])["set"]
    assert saved["title"] == "Английский"
    assert saved["cards"][0]["answer"] == "Кошка"

# Проверка неправильного файла
def test_invalid_file(app, file_path):
    file_path.write_text("invalid json", encoding="utf-8")
    result = app.import_set()
    assert result["ok"] is False
    assert app.list_sets()["sets"] == []

# Проверка одинаковых названий
def test_duplicate_title(app, file_path):
    app.import_set()
    result = app.import_set()
    assert result["conflict"] is True
    result = app.import_set("Новый набор")
    assert result["ok"] is True
    assert len(app.list_sets()["sets"]) == 2

# Проверка повторного совпадения названия
def test_repeated_duplicate(app, file_path):
    app.import_set()
    app.import_set()
    result = app.import_set("Английский")
    assert result["conflict"] is True
    assert len(app.list_sets()["sets"]) == 1

# Проверка отмены импорта
def test_cancel_import(app, file_path):
    app.import_set()
    app.import_set()
    result = app.cancel_import()
    assert result["cancelled"] is True
    assert app.pending_import is None
    assert len(app.list_sets()["sets"]) == 1

# Проверка независимости наборов
def test_independent_copy(app, file_path):
    original = app.import_set()["set_id"]
    app.import_set()
    copy = app.import_set("Копия")["set_id"]
    cards = [{"question": "Dog", "answer": "Собака"}]
    app.save_set("Копия", "", cards, copy)
    saved = app.get_set(original)["set"]["cards"]
    assert original != copy
    assert saved[0]["question"] == "Cat"
    assert saved[0]["answer"] == "Кошка"
