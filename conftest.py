import sys
from pathlib import Path

# Подключение основного проекта
project_path = Path(__file__).resolve().parent.parent / "StudyCards"
sys.path.insert(0, str(project_path))
