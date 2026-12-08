import sys
import pytest
from pathlib import Path

# Подключение основного проекта
project_path = Path(__file__).resolve().parent.parent / "StudyCards"
sys.path.insert(0, str(project_path))

from backend import StudyCards


# Создание тестовой базы данных
@pytest.fixture
def app(tmp_path):
    database = tmp_path / "test.db"
    application = StudyCards(database=database)

    yield application

    application.db.close()
