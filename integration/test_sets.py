import pytest


# Создание набора для проверок
@pytest.fixture
def study_set(app):
    app.register("student", "123456")
    cards = [
        {"question": "Cat", "answer": "Кошка"},
        {"question": "Dog", "answer": "Собака"}
    ]
    result = app.save_set("Английский", "Животные", cards)
    assert result["ok"] is True
    return result["set_id"]


# Проверка создания набора
def test_create_set(app, study_set):
    result = app.get_set(study_set)
    assert result["ok"] is True
    assert result["set"]["title"] == "Английский"
    assert result["set"]["description"] == "Животные"
    assert len(result["set"]["cards"]) == 2


# Проверка списка наборов
def test_list_sets(app, study_set):
    result = app.list_sets()
    assert len(result["sets"]) == 1
    assert result["sets"][0]["id"] == study_set
    app.logout()
    app.register("student2", "123456")
    assert app.list_sets()["sets"] == []


# Проверка редактирования набора
def test_edit_set(app, study_set):
    cards = app.get_set(study_set)["set"]["cards"]
    result = app.save_set("Животные", "Новые слова", cards, study_set)
    assert result["ok"] is True
    updated = app.get_set(study_set)["set"]
    assert updated["title"] == "Животные"
    assert updated["description"] == "Новые слова"


# Проверка добавления карточки
def test_add_card(app, study_set):
    cards = app.get_set(study_set)["set"]["cards"]
    cards.append({"question": "Bird", "answer": "Птица"})
    result = app.save_set("Английский", "Животные", cards, study_set)
    assert result["ok"] is True
    updated = app.get_set(study_set)["set"]["cards"]
    assert len(updated) == 3
    assert updated[2]["question"] == "Bird"
    assert updated[2]["answer"] == "Птица"


# Проверка редактирования карточки
def test_edit_card(app, study_set):
    cards = app.get_set(study_set)["set"]["cards"]
    cards[0]["question"] = "Kitten"
    cards[0]["answer"] = "Котёнок"
    result = app.save_set("Английский", "Животные", cards, study_set)
    assert result["ok"] is True
    updated = app.get_set(study_set)["set"]["cards"]
    assert updated[0]["question"] == "Kitten"
    assert updated[0]["answer"] == "Котёнок"


# Проверка удаления карточки
def test_delete_card(app, study_set):
    cards = app.get_set(study_set)["set"]["cards"]
    cards.pop(0)
    result = app.save_set("Английский", "Животные", cards, study_set)
    assert result["ok"] is True
    updated = app.get_set(study_set)["set"]["cards"]
    assert len(updated) == 1
    assert updated[0]["question"] == "Dog"


# Проверка удаления набора
def test_delete_set(app, study_set):
    result = app.delete_set(study_set)
    assert result["ok"] is True
    assert app.list_sets()["sets"] == []
    assert app.get_set(study_set)["ok"] is False
