from backend import StudyCards
# Проверка сохранения данных после перезапуска
def test_data_persistence(tmp_path):
    database = tmp_path / "test.db"
    app = StudyCards(database=database)
    app.register("student", "123456")
    cards = [{"question": "Cat", "answer": "Кошка"}]
    app.save_set("Английский", "", cards)
    app.db.close()

    app = StudyCards(database=database)
    try:
        result = app.login("student", "123456")
        assert result["ok"] is True
        assert len(app.list_sets()["sets"]) == 1
        assert app.list_sets()["sets"][0]["title"] == "Английский"
    finally:
        app.db.close()

# Проверка каскадного удаления
def test_cascade_delete(app):
    app.register("student", "123456")
    cards = [{"question": "Cat", "answer": "Кошка"}]
    result = app.save_set("Английский", "", cards)
    app.delete_set(result["set_id"])
    for table in ["study_sets", "cards", "answer_options", "test_attempts"]:
        count = app.db.execute(
            f"SELECT COUNT(*) FROM {table}"
        ).fetchone()[0]
        assert count == 0

# Проверка независимости баз данных
def test_database_isolation(app, tmp_path):
    app.register("student", "123456")
    second_app = StudyCards(database=tmp_path / "second.db")
    try:
        result = second_app.login("student", "123456")
        assert result["ok"] is False
    finally:
        second_app.db.close()
