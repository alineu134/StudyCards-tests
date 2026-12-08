import pytest
# Создание набора для тестирования
@pytest.fixture
def study_set(app):
    app.register("student", "123456")
    cards = [
        {"question": "Cat", "answer": "Кошка"},
        {"question": "Dog", "answer": "Собака"},
        {"question": "Bird", "answer": "Птица"},
        {"question": "Fish", "answer": "Рыба"}
    ]
    result = app.save_set("Английский", "", cards)
    return result["set_id"]

# Проверка количества вариантов ответа
def test_four_options(app, study_set):
    result = app.start_test(study_set)
    assert result["ok"] is True
    assert len(result["questions"]) == 4
    for question in result["questions"]:
        assert len(question["options"]) == 4

# Проверка правильных и неправильных вариантов
def test_correct_options(app, study_set):
    result = app.start_test(study_set)
    for question in result["questions"]:
        rows = app.db.execute(
            "SELECT is_correct FROM answer_options WHERE card_id = ?",
            (question["card_id"],)
        ).fetchall()
        values = [row["is_correct"] for row in rows]
        assert values.count(1) == 1
        assert values.count(0) == 3

# Проверка недостаточного количества карточек
def test_not_enough_cards(app, study_set):
    cards = [{"question": "Cat", "answer": "Кошка"}]
    result = app.save_set("Маленький набор", "", cards)
    result = app.start_test(result["set_id"])
    assert result["ok"] is False

# Получение правильных ответов
def get_answers(app, questions):
    answers = []
    for question in questions:
        row = app.db.execute(
            "SELECT id FROM answer_options WHERE card_id = ? AND is_correct = 1",
            (question["card_id"],)
        ).fetchone()
        answers.append(row["id"])
    return answers

# Проверка результата без ошибок
def test_all_correct(app, study_set):
    test = app.start_test(study_set)
    answers = get_answers(app, test["questions"])
    result = app.finish_test(test["token"], answers)
    assert result["ok"] is True
    assert result["correct"] == 4
    assert result["percentage"] == 100
    assert result["mistakes"] == []

# Проверка результата с ошибкой
def test_mistakes(app, study_set):
    test = app.start_test(study_set)
    answers = get_answers(app, test["questions"])
    row = app.db.execute(
        "SELECT id FROM answer_options WHERE card_id = ? AND is_correct = 0",
        (test["questions"][0]["card_id"],)
    ).fetchone()
    answers[0] = row["id"]
    result = app.finish_test(test["token"], answers)
    assert result["ok"] is True
    assert result["correct"] == 3
    assert result["percentage"] == 75
    assert len(result["mistakes"]) == 1

# Проверка сохранения результата
def test_save_result(app, study_set):
    test = app.start_test(study_set)
    answers = get_answers(app, test["questions"])
    app.finish_test(test["token"], answers)
    row = app.db.execute(
        "SELECT * FROM test_attempts WHERE set_id = ?",
        (study_set,)
    ).fetchone()
    assert row is not None
    assert row["total_questions"] == 4
    assert row["correct_answers"] == 4
    assert row["completed_at"] is not None
